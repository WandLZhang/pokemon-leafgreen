# Save-state RNG debugging (LeafGreen v1.1)

This guide documents how to diagnose a suspicious save-state reload streak in Generation III Pokemon LeafGreen and target dense miss windows instead of reloading blind.

## Problem

In a wild battle on Route 22, Lv3 Spearow sat at 9/15 HP with -3 Defense against Lv5 Rattata at 1/18 HP. Rattata outsped Spearow (11 Speed vs 9) and knocked it out in one Tackle (base 35 power, STAB, 95% accuracy).

Reloading Slot 0 192 times with delays between 0.4s and 1.4s produced zero Tackle misses. Under independent 5% trials, 192 straight hits has a 0.0053% chance, which points to a deterministic trap rather than plain luck.

## Debugging workflow

### 1. Decompress the RetroArch / mGBA save state

RetroArch mGBA states wrap an uncompressed `RASTATE\x01` image (528,472 bytes) inside `#RZIPv\x01#` zlib chunks. In LeafGreen states, `IWRAM` (`0x03000000`) starts at offset `0x19010` and `EWRAM` (`0x02000000`) starts at offset `0x21010`.

```python
import struct, zlib

def decompress_rzip(path: str) -> bytes:
    raw = open(path, "rb").read()
    assert raw[:8] == b"#RZIPv\x01#"
    out = bytearray()
    pos = 20
    while pos < len(raw):
        clen = struct.unpack_from("<I", raw, pos)[0]
        pos += 4
        out.extend(zlib.decompress(raw[pos : pos + clen]))
        pos += clen
    return bytes(out)
```

### 2. Inspect battle RAM in Slot 0

Reading LeafGreen USA v1.1 (`BPGE`, SHA1 `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e`) memory from the decompressed state shows what is already locked versus what rolls after reload.

| Symbol | GBA address | Slot 0 value | Meaning |
|---|---|---|---|
| `gRngValue` | `0x03005000` | `0x0042D092` | Current 32-bit LCG state |
| `gMain.vblankCounter2` | `0x03003114` | `377691` | Frame counter at save time |
| `gBattleTypeFlags` | `0x02022B4C` | `0x00000004` | Normal wild battle (`BATTLE_TYPE_IS_MASTER`, not first-battle tutorial) |
| `gBattleMons[0]` | `0x02023BE4` | Spearow Lv3, 9/15 HP | Stages `[6,6,3,6,6,6,6,6]` (-3 Def, neutral Acc/Eva), Keen Eye |
| `gBattleMons[1]` | `0x02023C3C` | Rattata Lv5, 1/18 HP | Stages `[6,6,6,6,6,6,6,6]` (neutral Acc/Eva), Run Away |
| `gChosenMoveByBattler[1]` | `0x02023DC6` | `33` (`MOVE_TACKLE`) | Opponent move is already locked before `"What will SPEAROW do?"` |
| `gBattlescriptCurrInstr` | `0x02023D74` | `0x081D69A3` | Battle script idle pointer |
| `gMoveResultFlags` | `0x02023DCC` | `0x00` | No pre-rolled miss flag |
| `gHitMarker` | `0x02023DD0` | `0x00000000` | No guaranteed-hit bit |

Because `gChosenMoveByBattler[1]` is already `33` in Slot 0, reloading on the action menu can't make Rattata pick Tail Whip instead of Tackle.

### 3. Verify the ROM accuracy check

Disassembling the retail LeafGreen v1.1 ROM confirms Tackle genuinely rolls a 5% miss chance:

- `gBattleMoves[33]` at `0x08250C50 + 33 * 12` has power `35` and accuracy `95` (`0x5F`).
- `sAccuracyStageRatios[6]` at `0x08250548 + 24` is `{1, 1}`, leaving `calc = 95`.
- `BattleScript_EffectHit` (`0x081D6972`) executes `attackcanceler`, then `accuracycheck BattleScript_PrintMoveMissed, ACC_CURR_MOVE`, then `attackstring`, `ppreduce`, `critcalc`, `damagecalc`, `typecalc`, and `adjustnormaldamage`.
- `Cmd_accuracycheck` (`0x0801DDD8`) clears all tutorial, weather, ability, item, and status overrides, calls `Random()` (`0x08044EDC`), and misses whenever `(Random() % 100) + 1 > 95`.
- `Random()` advances `gRngValue` with the Gen 3 LCG `s = (s * 0x41C64E6D + 0x6073) & 0xFFFFFFFF` and returns `s >> 16`.

### 4. Probe live post-hit states and map the LCG timeline

Save to an unused temporary slot right after Tackle executes (stopping at `gBattlescriptCurrInstr = 0x081D6988`, right before `datahpupdate`) across several different reload delays, then delete the temporary slot.

Four live probes showed the RNG advancing normally and producing distinct damage rolls:

| Probe | Frame delta | LCG steps from Slot 0 | `gBattleMoveDamage` (`0x02023D50`) | Required `r % 16` (base 27) |
|---|---|---|---|---|
| 1 | 330 | 988 (`3 * 330 - 2`) | 27 (100%) | 0 |
| 2 | 296 | 886 (`3 * 296 - 2`) | 24 (89-92%) | 8, 9, 10, 11 |
| 3 | 344 | 1029 (`3 * 344 - 3`) | 24 (89-92%) | 8, 9, 10, 11 |
| 4 | 376 | 1126 (`3 * 376 - 2`) | 22 (85%) | 15 |

Two facts stand out from those four samples:

1. `gRngValue` advances 3 times per VBlank frame while waiting on the battle menu and through the turn (`VBlankCB_Battle` at `0x08011708` plus per-frame callers).
2. Searching all offsets `d` from 1 to 450 before `0x081D6988` finds one unique match (`d = 239`) where all four probes satisfy their observed damage roll (LCG steps 647, 749, 790, and 887). Because `attackstring` prints `"Wild RATTATA used TACKLE!"` across roughly 70 to 90 frames between `accuracycheck` and `adjustnormaldamage`, `Cmd_accuracycheck` ran roughly 240 steps earlier (steps 330 to 650 for the original 0.4s to 1.4s delay sweep).

### 5. Scan Slot 0's LCG stream for dry streaks and dense windows

Forward-simulating the LCG from Slot 0's seed (`0x0042D092`) and grouping `(s >> 16) % 100 + 1 > 95` hits by `step % 3` exposes why the blind loop stalled:

- For `step % 3 == 1`, steps 165 to 450 (95 consecutive frames) contain zero misses, steps 620 to 885 (88 consecutive frames) contain zero misses, and all of steps 201 to 800 (200 frames) contain only 3 miss frames (451, 559, 619, a 1.5% rate).
- Across all three `step % 3` classes combined, steps 637 to 793 (52 consecutive frames) contain zero misses.
- Two nearby windows pack far more miss frames than average:
  - **Early cluster (steps 109 to 164):** 7 misses across 19 frames (109, 114, 122, 141, 143, 163, 164).
  - **Later cluster (steps 908 to 1072):** 13 misses across 55 frames (908, 911, 918, 939, 943, 947, 964, 1013, 1019, 1034, 1045, 1048, 1072), including 5 in `step % 3 == 1` and 6 in `step % 3 == 2`.

## Winning method

Instead of sweeping random delays inside the dry streak, aim reloads straight at the dense clusters at 2x fast-forward (about 120 to 140 fps):

1. Sweep short waits (0.18s to 0.38s after Load State, 0.12s between FIGHT and PECK) to cover steps 109 to 164.
2. Sweep medium waits (1.65s to 2.22s after Load State, 0.18s between FIGHT and PECK) to cover steps 908 to 1072.

Shot 10 (1.98s wait after Load State, 0.18s between FIGHT and PECK) landed inside the 908 to 1072 miss cluster in 44.6 seconds. Rattata's Tackle missed, and Spearow finished Rattata with Peck while keeping 9/15 HP.

## Android emulator ADB automation pitfalls

When automating save-state reloads over ADB on a touchscreen GBA emulator:

- **Open the Quick Menu with `input keyevent 4` (`BACK`), not a top-bar tap.** Incoming heads-up notifications appear over the top overlay bar and hijack taps into other apps.
- **Hold on-screen `A` for 85 to 90 ms (`input swipe x y x y 85`).** Android `input keyevent` presses often finish faster than one GBA frame and get dropped.
- **Verify foreground app focus on every non-fail branch.** Check `dumpsys window` for the emulator activity before treating any screen change as a win.
- **Re-check both HP bars after a short pause.** Tackle's impact flash hides the opponent's HP bar for a few frames, which can look like a KO on a single screenshot. Confirm after about 2.5 seconds that the enemy HP bar stays empty or your HP bar stays green.
- **Keep Slot 0 read-only during debugging.** Save diagnostic states only to a spare slot, pull them, delete the spare file, and return the active slot to 0.

## Sources

Primary ROM decompilation (`pret/pokefirered`, `master` branch):

- Gen 3 LCG implementation: [src/random.c](https://github.com/pret/pokefirered/blob/master/src/random.c), [include/random.h](https://github.com/pret/pokefirered/blob/master/include/random.h)
- Battle VBlank callback: [src/battle_main.c](https://github.com/pret/pokefirered/blob/master/src/battle_main.c)
- Accuracy check and random damage roll: [src/battle_script_commands.c](https://github.com/pret/pokefirered/blob/master/src/battle_script_commands.c)
- Standard hit script order (`accuracycheck` -> `attackstring` -> `adjustnormaldamage`): [data/battle_scripts_1.s](https://github.com/pret/pokefirered/blob/master/data/battle_scripts_1.s)
