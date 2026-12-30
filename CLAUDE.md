# Pokemon LeafGreen repo rules

This public repo tracks a Generation III **Pokemon LeafGreen** playthrough on GBA. Follow the same structure, verification standard, and writing rules used in `pokemon-emerald` and `pokemon-go`.

## Document split

- **`README.md`** holds live run state only: badges, current location, next steps, active party, upcoming gym, items on hand, training notes, gym roadmap, and decisions made.
- **`reference.md`** holds verified Gen 3 LeafGreen lookups only: mechanics, upcoming gym leader data, move data, learnsets, HM compatibility, LeafGreen wild encounter tables, item gates, and sources.
- **`rng-debugging.md`** holds the verified LeafGreen v1.1 save-state LCG inspection and targeted miss-window workflow.
- **Prune beaten content in place.** Delete beaten gyms, finished routes, and spent advice instead of keeping a history log. Rewrite wrong lines in place rather than stacking corrections underneath.
- **No recommendation engine code.** Run throwaway queries against `pret/pokefirered` when answering a question; never commit a battle or team-advice engine.

## Source verification (primary ROM first)

- Check every LeafGreen claim directly against **`pret/pokefirered`** (`master` branch) before writing it into `README.md`, `reference.md`, or chat:
  - Moves: `src/data/battle_moves.h`
  - Learnsets and evolutions: `src/data/pokemon/level_up_learnsets.h`, `src/data/pokemon/evolution.h`
  - HM/TM compatibility and stats: `src/data/pokemon/tmhm_learnsets.h`, `src/data/pokemon/species_info.h`
  - Trainers and gyms: `src/data/trainers.h`, `src/data/trainer_parties.h`
  - Wild encounters: `src/data/wild_encounters.json` (**always read the `_LeafGreen` table, never `_FireRed`**)
  - Item gates and events: `data/maps/<MapName>/scripts.inc`, `map.json`, `text.inc`
- Hunt these five contamination classes on every edit:
  1. **FireRed vs LeafGreen** (version exclusives and shifted rates, such as Route 3 Nidoran female 14% / male 1% and Viridian Forest Metapod 10% / Kakuna 5%).
  2. **Gen 1 Red/Blue vs Gen 3 FRLG** (Brock's Onix has Rock Tomb, not Bide; Route 22 has no Nidoran; Bulbasaur learns Vine Whip at 10, not 13).
  3. **Emerald/RSE vs FRLG** (Vs. Seeker works outdoors in FRLG; Exp. Share needs 50 owned species on Route 15; HM badge order differs and Dive isn't an HM).
  4. **Gen 4+ drift** (physical/special split is by type in Gen 3; Tackle is 35 power / 95% accuracy; Vine Whip is 35 power / 10 PP; Giga Drain is 60 power / 5 PP; TMs are single use).
  5. **Evolution-shifts-move traps** (e.g. Bulbasaur evolves at 16, pushing Razor Leaf from 20 to 22; Pikachu must hit 26 for Thunderbolt before using a Thunder Stone).

## Verification workflow (`/verify`)

- Run `/verify` (`.claude/commands/verify.md` or `.agents/skills/verify-leafgreen/SKILL.md`) to dispatch narrow, parallel, read-only audit agents.
- **Auto-fix findings immediately.** Verify each finding yourself, apply every confirmed fix to `README.md` and `reference.md`, run `python3 scripts/check_repo.py`, commit, and push. Never hand back a to-do list.

## Writing rules

- **Contract negatives only.** Write `can't`, `don't`, `doesn't`, `isn't`, `aren't`, `didn't`, `won't`. Write `it is`, `that is`, `there is`, `he has`, `you will` in full so `'s` only shows possession.
- **ASD-STE100 plain prose.** Active voice, present tense, one idea per sentence, short sentences, American spelling, no AI slop, no em dashes in short replies.
- **Walkthrough replies:** When the user asks for next actions or what to do now, write out the full concrete step-by-step walkthrough from `README.md` directly in chat (including trainer teams, matchup calls, items, and warnings) instead of over-summarizing.
- **Banned prose patterns:** numeric tilde (`~`), `exact`/`exactly`, `guard`/`guarded`, and backticks around plain prices, dates, or counts.

## Public repo hooks and hygiene

- Enable repo git hooks once after cloning: `git config core.hooksPath .githooks`.
- Run `python3 scripts/check_repo.py` before pushing. It enforces secret scrubbing, zero AI attribution, markdown formatting, writing lint, and link integrity.
- Never commit ROMs, save files, secrets, or AI attribution trailers (`Co-Authored-By`, "Generated with", robot emoji).
