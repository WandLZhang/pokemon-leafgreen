# Pokemon LeafGreen run

Pokemon LeafGreen on GBA. Starter: Bulbasaur.

Game data: [reference.md](reference.md). Save-state RNG debugging: [rng-debugging.md](rng-debugging.md). Repo rules and audit workflow: [CLAUDE.md](CLAUDE.md).

## Progress

- **Badges:** Boulder, Cascade
- **Position:** Cerulean City (Misty beaten, Abra caught), heading south to Vermilion City
- **Next gym:** Lt. Surge, Vermilion City, Electric

## Route ahead

1. **Cerulean burglarized house → Route 5 → Vermilion City → S.S. Anne.**
   - Walk through the northeast burglarized house and beat the **Team Rocket Grunt** (Machop 17, Drowzee 17) for **TM28 Dig** to open the south path.
   - Take Route 5 → Underground Path → Route 6 → **Vermilion City** (switch-train **Abra** on Route 6 trainers toward lv16 Kadabra).
   - In Vermilion City, grab the **Vs. Seeker** (Cooltrainer woman in the Pokemon Center) and **Bike Voucher** (Pokemon Fan Club Chairman).
   - Clear **S.S. Anne** for **HM01 Cut** (Captain), **TM31 Brick Break**, and **TM44 Rest**. Teach Cut to **Paras** so Ivysaur keeps its moves.
2. **Diglett's Cave + zero-waste Nidoking loop (right after S.S. Anne, before Lt. Surge).**
   - Enter **Diglett's Cave** (east of Vermilion). Wild **Diglett** spawns at **lv15-22 (95%)** and **Dugtrio** at **lv29-31 (5%)**, giving an instant zero-grind answer to Surge if needed.
   - Walk through Diglett's Cave to **Route 2**. In one pass, Cut south to the Route 2 East Gate for **HM05 Flash** (10 owned species), Cut west into **Pewter City** for **Old Amber** (Museum back room), and walk east into **Route 3** to catch **Nidoran female (14%, lv6-7)**.
   - Walk back through Diglett's Cave → Route 6 → Underground Path to the **Route 5 north entrance**, and trade Nidoran female to **Saige** for **MR. NIDO** (Nidoran male, Lonely nature, 25 Attack / 22 Speed / 22 Sp. Atk IVs, 1.5x EXP, holds a Tiny Mushroom; obeys up to lv30 with Cascade Badge).
   - Train MR. NIDO with 1.5x EXP and Vs. Seeker to **lv16** (Nidorino), use Mt. Moon's **Moon Stone before lv22** for **Thrash at 22**, and teach **TM28 Dig**.
3. **Gym 3: Lt. Surge, Vermilion City.** Cut the bush outside the gym, solve the trash-can switch puzzle (second switch sits directly adjacent to the first), and sweep Surge with Nidoking (TM28 Dig) or a Diglett's Cave Diglett/Dugtrio.

### Locked, come back later

| Blocked | Needs | Unlocks at |
|---|---|---|
| Viridian City bush Potion and Dream Eater tutor | Cut in the field | HM01 from S.S. Anne (Cascade Badge already obtained) |
| Pewter Museum back room (Old Amber) | Cut in the field | HM01 from S.S. Anne (grab on Diglett's Cave loop) |
| Route 4 Lass Crissy (2x Paras 31, Parasect 31) | Surf in the field | Gym 5, Soul Badge + HM03 from Safari Zone (Surf south from Route 24 past Cerulean Cave) |
| Cerulean Bike Shop | Bike Voucher | Pokemon Fan Club Chairman in Vermilion City |
| Cross-gen evolutions (Crobat, Blissey, Steelix) | National Pokedex | Hall of Fame + 60 Kanto species owned + One Island visit |

## Party

Core squad plus recent catches (confirm current levels and active 6 after S.S. Anne):

- **Core leveled:** Ivysaur (Sleep Powder, Vine Whip/Razor Leaf), Pikachu (lv15+, ThunderShock, Quick Attack, Thunder Wave, Double Team), Mankey (Mega Punch, Karate Chop), Spearow.
- **Training priority:** **Abra** (switch-train to lv16 Kadabra first: only 1,975 EXP from lv10 to lv16), then **MR. NIDO → Nidoking** (after Diglett's Cave loop).
- **HM utility:** **Paras** (keep unleveled for Cut + Flash).
- **Boxed / lower priority:** **Sandshrew**, **Geodude**, **Beedrill** (Diglett's Cave gives instant lv15-31 Ground for Surge, and Nidoking fills the permanent Ground slot); **Magikarp lv5** (needs 9,844 EXP to lv20 Gyarados; strong physical Intimidate attacker, weak Special Water in Gen 3; train after Abra or wait for Exp. Share, and keep it out of Surge's gym).

## Gym 3: Lt. Surge, Vermilion City

Surge carries **1 Super Potion** and **1 Full Heal**. Zero coverage moves hit Ground super-effectively: against Ground types, Surge only has Tackle, Quick Attack, and SonicBoom (fixed 20 HP).

| Pokemon | Lv | Moves | Ground |
|---|---|---|---|
| Voltorb (Electric) | 21 | SonicBoom, Tackle, Screech, Shock Wave | **2x** |
| Pikachu (Electric) | 18 | Quick Attack, Thunder Wave, Double Team, Shock Wave | **2x** |
| Raichu (Electric) | 24 | Quick Attack, Thunder Wave, Double Team, Shock Wave | **2x** |

Reward: Thunder Badge (unlocks Fly in the field), TM34 Shock Wave, $2,400.

**Nidoking (TM28 Dig) or a fresh Diglett's Cave Diglett/Dugtrio sweeps solo.** Watch Voltorb's SonicBoom (always 20 HP) and Raichu's Double Team. Ivysaur resists Electric as backup.

Gym trainers: Sailor Dwayne (Pikachu 21, Pikachu 21), Engineer Baily (Voltorb 21, Magnemite 21), Gentleman Tucker (Pikachu 23).

## Items on hand

| Item | Goes to |
|---|---|
| Running Shoes | Active (hold B to run) |
| Helix Fossil | Revive into Omanyte later at Cinnabar Lab |
| S.S. Ticket | Board S.S. Anne at Vermilion harbor |
| TM03 Water Pulse | Hold (good Special Water move for Lapras/Starmie/Nidoking before Surf) |
| TM39 Rock Tomb | Hold (good Rock coverage on Mankey or Nidoking) |
| Potion x8, Antidote x4 | Bag (restock Super Potions as needed) |

## Training

- **Abra → Kadabra at 16 first** (only 1,975 EXP from lv10; learns Confusion immediately, Psybeam 21).
- **Skip grinding sub-lv10 Sandshrew or Geodude for Surge.** Diglett's Cave next to Vermilion spawns lv15-22 Diglett (95%) and lv29-31 Dugtrio (5%) ready out of the box, and Nidoking takes the permanent Ground slot.
- **Magikarp lv5 → Gyarados at 20** takes 9,844 EXP (Slow group). Keep it out of Surge's Electric gym; train it after Abra if you want an Intimidate physical attacker (note Water and Dark are Special off 60 Sp. Atk in Gen 3, so Lapras or Starmie hits harder with Surf).
- **Ivysaur → Razor Leaf at 22, Venusaur at 32.**
- **Spearow → Fearow at 20.** Fast Fly carrier once Surge's badge unlocks Fly.
- **Keep Cut off Ivysaur.** Teach HM01 Cut (and HM05 Flash) to **Paras**.

## Gym answers

| Gym | Type | Answer |
|---|---|---|
| 3 Lt. Surge | Electric | Nidoking (TM28 Dig) or fresh Diglett's Cave Diglett/Dugtrio; Ivysaur resists Electric |
| 4 Erika | Grass | Fearow, Vulpix/Ninetales (LeafGreen exclusive), or Kadabra |
| 5 Koga | Poison | Kadabra or Slowbro/Starmie (LeafGreen exclusives). Avoid Ground leads: both Koffing and Weezing have Levitate |
| 6 Sabrina | Psychic | Snorlax (Body Slam, Shadow Ball) or physical Fearow/Gyarados |
| 7 Blaine | Fire | Starmie, Slowbro, Lapras, or Gyarados (Surf) |
| 8 Giovanni | Ground | Venusaur and a Surf user |

## Decisions made

- **LeafGreen version exclusives to plan around:** Staryu/Starmie, Slowpoke/Slowbro, Vulpix/Ninetales, Bellsprout, Sandshrew, Pinsir, and Magmar. Ekans, Oddish, Growlithe, Psyduck, Shellder, Scyther, and Electabuzz are FireRed-only.
- **Nidoking path in LeafGreen:** Wild Nidoran male is 1% on Route 3 (and 5% in Safari Zone later). Catch Nidoran female (14%) on Route 3 and trade it to Saige at the Route 5 Underground Path north entrance for **MR. NIDO** (Lonely nature, 25 Attack / 22 Speed / 22 Sp. Atk IVs, 1.5x EXP). Evolve at 16 into Nidorino, then use Mt. Moon's Moon Stone before lv22 for Thrash 22. Only grind the 1% Route 3 wild spawn if you want a custom nickname.
- **Spearow beats Pidgey for Fly.** Fearow arrives at lv20 with 90 Attack and 100 Speed. Pidgey waits until lv36 for Pidgeot (80 Attack, 91 Speed).
- **Wait until lv26 to evolve Pikachu** unless you use TM24 Thunderbolt. Raichu learns no moves by leveling up after evolving (the Two Island Move Maniac can still teach Thunderbolt at lv1).
