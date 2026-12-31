# Generation III reference (LeafGreen)

This file covers Gen 3 FireRed and LeafGreen data only. Notes mark differences from FireRed, Gen 1 (Red and Blue), and Emerald.

## Rules that break modern and Gen 1 advice

- **Type sets physical or special for every move.** Normal, Fighting, Flying, Ground, Rock, Bug, Ghost, Poison, and Steel are physical. Fire, Water, Grass, Electric, Psychic, Ice, Dragon, and Dark are special. So Bite runs off Special Attack and Shadow Ball runs off Attack.
- **Dark types are immune to Psychic moves.** Kadabra can't hit Dark-type targets with Psychic.
- **Status immunity depends on the move or status.** Thunder Wave fails against Ground types. Poison and Steel types, including Bulbasaur, can't take the poison status from Poison Sting or PoisonPowder.
- **TMs are single use.**
- **Move Deleter lives in Fuchsia City, in the house west of the Pokemon Center.** That is the only way to remove an HM move.
- **Move Maniac lives on Two Island.** Relearning a move costs 2 Tiny Mushrooms or 1 Big Mushroom (wild Paras carry Tiny Mushrooms at 50% and Big Mushrooms at 5%).
- **Vs. Seeker enables trainer rematches.** Get it from the Cooltrainer woman inside the Vermilion Pokemon Center. It recharges every 100 steps anywhere and works on outdoor route, town, and city maps (excluding areas such as Viridian Forest). Each eligible defeated trainer has a 70% chance to accept a rematch.
- **Exp. Share arrives late.** Oak's Aide in the Route 15 west gate (2F) hands it over once you own **50 species**. It splits EXP 50/50 between the holder and battle participants.
- **HM field unlocks follow badge order (7 HMs total; Dive isn't an HM in LeafGreen):**
  1. Boulder Badge (Brock): **Flash**
  2. Cascade Badge (Misty): **Cut**
  3. Thunder Badge (Lt. Surge): **Fly**
  4. Rainbow Badge (Erika): **Strength**
  5. Soul Badge (Koga): **Surf**
  6. Marsh Badge (Sabrina): **Rock Smash**
  7. Volcano Badge (Blaine): **Waterfall**
- **Traded obedience caps:** lv10 with 0 badges, lv30 at Cascade (2), lv50 at Rainbow (4), lv70 at Marsh (6), and all levels at Earth (8). Pokemon you catch yourself always obey.
- **Cross-gen evolutions lock until the National Pokedex.** Golbat can't evolve into Crobat (nor Onix into Steelix or Chansey into Blissey) until you clear the Hall of Fame, own 60 Kanto species, and visit One Island. Steelix also needs a trade holding Metal Coat.
- **LeafGreen wild exclusives** (absent from FireRed): Bellsprout, Weepinbell, Sandshrew, Sandslash, Vulpix, Slowpoke, Slowbro, Staryu, Pinsir, Magmar, Muk (wild), Kingler (wild), plus post-game Marill, Misdreavus, Sneasel, Remoraid, and Mantine.
- **Battle RNG advances every frame on the menu, while the opponent's move locks beforehand.** `VBlankCB_Battle` advances the 32-bit LCG (`s = s * 0x41C64E6D + 0x6073`) while you wait on the fight menu, so changing your wait time rerolls accuracy, critical hits, and damage. The opponent's chosen move (`gChosenMoveByBattler`) is already locked before `"What will <MON> do?"` appears. See [rng-debugging.md](rng-debugging.md) for the full save-state LCG inspection and dense-window targeting workflow.

## Gym leaders

Delete beaten gyms from this file. Badge unlocks live in the rules list above.

### Gym 3, Lt. Surge, Vermilion City

Surge carries 1 Super Potion and 1 Full Heal. Shock Wave never misses and replaces Thunderbolt from Red and Blue.

| Pokemon | Lv | Moves |
|---|---|---|
| Voltorb | 21 | SonicBoom, Tackle, Screech, Shock Wave |
| Pikachu | 18 | Quick Attack, Thunder Wave, Double Team, Shock Wave |
| Raichu | 24 | Quick Attack, Thunder Wave, Double Team, Shock Wave |

Reward: Thunder Badge (Fly in field), TM34 Shock Wave, $2,400.

Gym trainers: Sailor Dwayne (Pikachu 21, Pikachu 21), Engineer Baily (Voltorb 21, Magnemite 21), Gentleman Tucker (Pikachu 23).

## Move data

| Move | Type | Category | Power | Acc | PP | Notes |
|---|---|---|---|---|---|---|
| Tackle | Normal | Physical | 35 | 95 | 35 | 35 power and 95 accuracy in Gen 3 |
| Growl | Normal | Status | — | 100 | 40 | Lowers Attack by 1 stage |
| Leech Seed | Grass | Status | — | 90 | 10 | Drains 1/8 max HP per turn; fails on Grass types |
| Vine Whip | Grass | Special | 35 | 100 | 10 | Only 10 PP in Gen 3 |
| PoisonPowder | Poison | Status | — | 75 | 35 | Poisons target; fails on Poison and Steel types |
| Sleep Powder | Grass | Status | — | 75 | 15 | Puts target to sleep |
| Razor Leaf | Grass | Special | 55 | 95 | 25 | High critical-hit ratio |
| Rock Tomb | Rock | Physical | 50 | 80 | 10 | Lowers target Speed by 1 stage; TM39 from Brock |
| Defense Curl | Normal | Status | — | — | 40 | Raises Defense by 1 stage |
| Bind | Normal | Physical | 15 | 75 | 20 | Traps target 2-5 turns |
| Low Kick | Fighting | Physical | weight | 100 | 20 | Scales by target weight (20 to 120); hits Onix (210.0 kg) for 120 power |
| Karate Chop | Fighting | Physical | 50 | 100 | 25 | High critical-hit ratio |
| Double Kick | Fighting | Physical | 30 x 2 | 100 | 30 | Hits twice (60 total power) |
| ThunderShock | Electric | Special | 40 | 100 | 30 | 10% paralysis chance |
| Thunder Wave | Electric | Status | — | 100 | 20 | Paralyzes target; fails on Ground types |
| Cut | Normal | Physical | 50 | 95 | 30 | HM01; requires Move Deleter in Fuchsia to remove |
| Water Pulse | Water | Special | 60 | 100 | 20 | 20% confusion chance; TM03 from Misty |
| Swift | Normal | Physical | 60 | never misses | 20 | Ignores accuracy and evasion stages |
| Rapid Spin | Normal | Physical | 20 | 100 | 40 | Clears Leech Seed, Spikes, and binding moves |
| Recover | Normal | Status | — | — | 20 | Restores 50% max HP |
| Bullet Seed | Grass | Special | 10 x 2-5 | 100 | 30 | TM09 in Mt. Moon 1F; averages 30 power in Gen 3 |
| Thief | Dark | Special | 40 | 100 | 10 | Special in Gen 3; TM46 in Mt. Moon B2F; user must hold nothing |
| Dig | Ground | Physical | 60 | 100 | 10 | 2-turn attack; escapes caves; TM28 from Cerulean Rocket Grunt |

## Learnsets

Next milestone per early candidate:

| Pokemon | Next key move | At | Evolves |
|---|---|---|---|
| Bulbasaur | Vine Whip 10, Sleep Powder 15 | 10 | Ivysaur 16. Evolving shifts Razor Leaf from 20 to **22** |
| Metapod | Confusion 10 (on evolving), Sleep Powder 15 | 10 | Butterfree 10 (Compound Eyes boosts Sleep Powder to 97.5% accuracy) |
| Kakuna | Fury Attack 10 (on evolving), Twineedle 20 | 10 | Beedrill 10 |
| Mankey | Low Kick 6, Karate Chop 11 | 6 | Primeape 28 |
| Pikachu | Thunder Wave 8, Thunderbolt 26 | 8 | Raichu (Thunder Stone). Wait until **26** for Thunderbolt |
| Spearow | Fury Attack 13, Aerial Ace 25 | 13 | Fearow 20. Evolving drops Aerial Ace 25 (Fearow learns Pursuit at 26 instead) |
| Nidoran female | Double Kick 12 | 12 | Nidorina 16 → Nidoqueen (Moon Stone). Use Moon Stone before 22 for **Body Slam 22** |
| Nidoran male | Double Kick 12 | 12 | Nidorino 16 → Nidoking (Moon Stone). Use Moon Stone before 22 for **Thrash 22** |
| Geodude | Rock Throw 11, Magnitude 16 | 11 | Graveler 25. Evolving pushes Earthquake from 36 to **45** |
| Magikarp | Tackle 15 | 15 | Gyarados 20 (learns Bite 20, Dragon Rage 25) |
| Abra | Confusion 16 (on evolving) | 16 | Kadabra 16 (Alakazam needs a trade) |

Full runs (Gen 3 FRLG):

**Bulbasaur**: Tackle 1, Growl 4, **Leech Seed 7**, **Vine Whip 10**, PoisonPowder 15, **Sleep Powder 15**, Razor Leaf 20, Sweet Scent 25, Growth 32, Synthesis 39, SolarBeam 46. **Ivysaur at 16.**

**Ivysaur**: Tackle 1, Growl 1/4, Leech Seed 1/7, Vine Whip 10, PoisonPowder 15, Sleep Powder 15, **Razor Leaf 22**, Sweet Scent 29, Growth 38, Synthesis 47, SolarBeam 56. **Venusaur at 32.**

**Venusaur**: same up to Sweet Scent 29 (plus Vine Whip at lv1), then Growth 41, Synthesis 53, SolarBeam 65. Base stats: 80 HP, 82 Atk, 83 Def, 100 SpA, 100 SpD, 80 Spe.

**Caterpie / Metapod / Butterfree**: Caterpie (Tackle 1, String Shot 1) → Metapod at 7 (Harden 7) → **Butterfree at 10**: **Confusion 1/10**, PoisonPowder 13, Stun Spore 14, **Sleep Powder 15**, Supersonic 18, Whirlwind 23, Gust 28, Psybeam 34, Safeguard 40, Silver Wind 47. Compound Eyes raises Sleep Powder from 75% to 97.5% accuracy (80 SpA, 70 Spe).

**Weedle / Kakuna / Beedrill**: Weedle (Poison Sting 1, String Shot 1) → Kakuna at 7 (Harden 7) → **Beedrill at 10**: Fury Attack 1/10, Focus Energy 15, **Twineedle 20**, Rage 25, Pursuit 30, Pin Missile 35, Agility 40, Endeavor 45 (80 Atk, 40 Def, 75 Spe).

**Mankey**: Scratch 1, Leer 1, **Low Kick 6**, **Karate Chop 11**, Fury Swipes 16, Focus Energy 21, Seismic Toss 26, Cross Chop 31, Swagger 36, Screech 41, Thrash 46. **Primeape at 28** (Rage 28, Cross Chop 35, Swagger 44, Screech 53, Thrash 62).

**Pikachu**: ThunderShock 1, Growl 1, Tail Whip 6, **Thunder Wave 8**, Quick Attack 11, Double Team 15, Slam 20, **Thunderbolt 26**, Agility 33, Thunder 41, Light Screen 50. **Raichu** via Thunder Stone learns no level-up moves after evolving (Thunderbolt is a lv1 move via Move Maniac).

**Spearow**: Peck 1, Growl 1, Leer 7, Fury Attack 13, Pursuit 19, **Aerial Ace 25**, Mirror Move 31, **Drill Peck 37**, Agility 43. **Fearow at 20** (Pursuit 26, Mirror Move 32, **Drill Peck 40**, Agility 47; drops Aerial Ace 25).

**Nidoran female**: Growl 1, Scratch 1, Tail Whip 8, **Double Kick 12**, Poison Sting 17, Bite 20, Helping Hand 23, Fury Swipes 30, Flatter 38, Crunch 47. **Nidorina at 16** (Poison Sting 18, Bite 22, Helping Hand 26, Fury Swipes 34, Flatter 43, Crunch 53). **Nidoqueen** via Moon Stone drops remaining Nidorina moves and learns **Body Slam 22** (evolve before 22) and **Superpower 43**.

**Nidoran male**: Leer 1, Peck 1, Focus Energy 8, **Double Kick 12**, Poison Sting 17, Horn Attack 20, Helping Hand 23, Fury Attack 30, Flatter 38, Horn Drill 47. **Nidorino at 16** (Poison Sting 18, Horn Attack 22, Helping Hand 26, Fury Attack 34, Flatter 43, Horn Drill 53). **Nidoking** via Moon Stone drops remaining Nidorino moves and learns **Thrash 22** (evolve before 22) and **Megahorn 43**.

**Geodude**: Tackle 1, Defense Curl 1, Mud Sport 6, **Rock Throw 11**, **Magnitude 16**, Selfdestruct 21, Rollout 26, Rock Blast 31, Earthquake 36, Explosion 41, Double-Edge 46. **Graveler at 25** (Rollout 29, Rock Blast 37, **Earthquake 45**, Explosion 53, Double-Edge 62; Golem needs a trade).

**Kadabra**: Teleport 1, Kinesis 1, **Confusion 1/16**, Disable 18, **Psybeam 21**, Reflect 23, Recover 25, Future Sight 30, Role Play 33, **Psychic 36**, Trick 43.

**Staryu** (LeafGreen exclusive): Tackle 1, Harden 1, Water Gun 6, Rapid Spin 10, **Recover 15**, Camouflage 19, Swift 24, BubbleBeam 28, Minimize 33, Light Screen 37, Cosmic Power 42, Hydro Pump 46. **Starmie** via Water Stone drops all other Staryu moves and learns **Confuse Ray 33** (evolve before 33 if wanted; Recover stays relearnable at lv1). Base stats: 115 Speed, 100 Sp. Atk; takes Surf, Thunderbolt, Ice Beam, Psychic.

**Slowpoke** (LeafGreen exclusive): Curse 1, Yawn 1, Tackle 1, Growl 6, Water Gun 13, Confusion 17, Disable 24, Headbutt 29, Amnesia 36, **Psychic 40**, Psych Up 47. **Slowbro at 37** (Withdraw 37, **Psychic 44**, Psych Up 55; Slowking needs a King's Rock trade plus National Dex).

## HM compatibility

| Pokemon | HMs it can learn |
|---|---|
| Bulbasaur / Ivysaur / Venusaur | Cut, Strength, Flash, Rock Smash |
| Butterfree | Flash |
| Beedrill | Cut, Rock Smash |
| Mankey / Primeape | Strength, Rock Smash |
| Pikachu / Raichu | Strength, Flash, Rock Smash |
| Spearow / Fearow | Fly |
| Pidgey / Pidgeotto / Pidgeot | Fly |
| Nidoran / Nidorina / Nidorino | Cut, Strength, Rock Smash |
| Nidoqueen / Nidoking | Cut, **Surf**, Strength, Rock Smash |
| Paras / Parasect | Cut, Flash, Rock Smash |
| Diglett / Dugtrio | Cut, Rock Smash |
| Meowth / Persian | Cut, Flash |
| Gyarados | **Surf**, Strength, Rock Smash, Waterfall |
| Staryu / Starmie | **Surf**, Flash, Waterfall |
| Slowbro | **Surf**, Strength, Flash, Rock Smash |
| Lapras | **Surf**, Strength, Rock Smash, Waterfall |

## Wild locations (LeafGreen)

Rates below come from the `_LeafGreen` encounter tables in `pret/pokefirered`.

| Area | LeafGreen encounters | Notes |
|---|---|---|
| Route 1 | Pidgey 2-5 (50%), Rattata 2-4 (50%) | Mart clerk gives a free Potion |
| Route 22 | Rattata 2-5 (45%), **Mankey 2-5 (45%)**, **Spearow 3-5 (10%)** | No Nidoran in FRLG (unlike Gen 1) |
| Route 2 | Rattata 2-5 (45%), Pidgey 2-5 (45%), Caterpie 4-5 (5%), Weedle 4-5 (5%) | — |
| Viridian Forest | Caterpie 3-5 (40%), Weedle 3-5 (40%), **Metapod 4-6 (10%)**, Kakuna 5 (5%), **Pikachu 3-5 (5%)** | FireRed swaps Metapod (5%) and Kakuna (10%) |
| Route 3 | Spearow 6-8 (35%), Pidgey 6-7 (30%), **Nidoran female 6-7 (14%)**, Mankey 7 (10%), Jigglypuff 3-7 (10%), **Nidoran male 6 (1%)** | FireRed flips the Nidoran odds (male 14%, female 1%) |
| Mt. Moon 1F | Zubat 7-10 (69%), Geodude 7-9 (25%), Paras 8 (5%), Clefairy 8 (1%) | One visible Moon Stone on 1F |
| Mt. Moon B1F | **Paras 5-10 (100%)** | Best spot for Tiny/Big Mushrooms and a Cut/Flash carrier |
| Mt. Moon B2F | Zubat 8-11 (49%), Geodude 9-10 (30%), Paras 10-12 (15%), **Clefairy 10-12 (6%)** | One hidden Moon Stone and fossils here (wild Clefairy hold Moon Stones at 5%) |
| Route 4 (east) | Spearow 8-12 (35%), Rattata 8-12 (35%), **Sandshrew 6-12 (25%)**, Mankey 10-12 (5%) | Sandshrew is LeafGreen-exclusive (FireRed has Ekans) |
| Route 24 | **Bellsprout 12-14 (25%)**, Weedle 7 (20%), Caterpie 7 (20%), Pidgey 11-13 (15%), **Abra 8-12 (15%)**, Metapod 8 (4%), Kakuna 8 (1%) | Bellsprout is LeafGreen-exclusive (FireRed has Oddish) |
| Route 25 | **Bellsprout 12-14 (25%)**, Weedle 8 (20%), Caterpie 8 (20%), Pidgey 11-13 (15%), **Abra 9-13 (15%)**, Metapod 9 (4%), Kakuna 9 (1%) | Bill's Sea Cottage at the east end (S.S. Ticket) |
| Diglett's Cave | **Diglett 15-22 (95%)**, **Dugtrio 29-31 (5%)** | Instant zero-grind Ground counter for Lt. Surge |

## Item chain

| Item | Where | Trigger |
|---|---|---|
| Oak's Parcel | Viridian City Poke Mart | Enter the Mart on your first visit |
| Pokedex + 5 Poke Balls | Oak's Lab, Pallet Town | Deliver Oak's Parcel |
| Town Map | Rival's house, Pallet Town | Talk to Daisy after getting the Pokedex |
| Teachy TV | Old man, north Viridian City | After delivering Oak's Parcel |
| Running Shoes | Oak's Aide, east exit of Pewter City | Beat Brock |
| Vs. Seeker | Cooltrainer woman, Vermilion Pokemon Center | Talk to her; recharges every 100 steps anywhere, usable outdoors (70% rematch chance) |
| HM05 Flash | Oak's Aide, Route 2 east gate | Own **10 species**; field use needs Boulder Badge |
| HM01 Cut | Captain, S.S. Anne | Rub the Captain's back; field use needs Cascade Badge |
| HM02 Fly | Girl in hidden house on Route 16 | Cut the bush on Route 16; field use needs Thunder Badge |
| HM03 Surf | Secret House, Safari Zone | Reach the back of Area 3; field use needs Soul Badge |
| HM04 Strength | Warden's house, Fuchsia City | Return the Gold Teeth from Safari Zone; field use needs Rainbow Badge |
| Exp. Share | Oak's Aide, Route 15 west gate 2F | Own **50 species** |
| MR. NIDO (Nidoran male) | Saige, Route 5 Underground Path north entrance | Trade Nidoran female (LeafGreen); Lonely nature, IVs 19/25/18/22/22/15, 1.5x EXP, holds Tiny Mushroom; matches traded level |

## Sources

Primary ROM decompilation (`pret/pokefirered`, `master` branch):

- Moves and weights: [battle_moves.h](https://github.com/pret/pokefirered/blob/master/src/data/battle_moves.h), [pokedex_entries.h](https://github.com/pret/pokefirered/blob/master/src/data/pokemon/pokedex_entries.h)
- Learnsets, evolutions, HMs, base stats: [level_up_learnsets.h](https://github.com/pret/pokefirered/blob/master/src/data/pokemon/level_up_learnsets.h), [evolution.h](https://github.com/pret/pokefirered/blob/master/src/data/pokemon/evolution.h), [tmhm_learnsets.h](https://github.com/pret/pokefirered/blob/master/src/data/pokemon/tmhm_learnsets.h), [species_info.h](https://github.com/pret/pokefirered/blob/master/src/data/pokemon/species_info.h)
- Trainers, gyms, and payouts: [trainers.h](https://github.com/pret/pokefirered/blob/master/src/data/trainers.h), [trainer_parties.h](https://github.com/pret/pokefirered/blob/master/src/data/trainer_parties.h), [battle_main.c](https://github.com/pret/pokefirered/blob/master/src/battle_main.c), [battle_script_commands.c](https://github.com/pret/pokefirered/blob/master/src/battle_script_commands.c)
- Battle RNG and move scripts: [random.c](https://github.com/pret/pokefirered/blob/master/src/random.c), [random.h](https://github.com/pret/pokefirered/blob/master/include/random.h), [battle_scripts_1.s](https://github.com/pret/pokefirered/blob/master/data/battle_scripts_1.s)
- Wild encounters (LeafGreen vs FireRed): [wild_encounters.json](https://github.com/pret/pokefirered/blob/master/src/data/wild_encounters.json)
- Badge HM unlocks, obedience, Vs. Seeker, and National Dex evolution lock: [party_menu.c](https://github.com/pret/pokefirered/blob/master/src/party_menu.c), [party_menu.h](https://github.com/pret/pokefirered/blob/master/include/constants/party_menu.h), [battle_util.c](https://github.com/pret/pokefirered/blob/master/src/battle_util.c), [vs_seeker.c](https://github.com/pret/pokefirered/blob/master/src/vs_seeker.c), [item_use.c](https://github.com/pret/pokefirered/blob/master/src/item_use.c), [pokemon.c](https://github.com/pret/pokefirered/blob/master/src/pokemon.c)
- Map scripts and item gates: [Route1/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/Route1/scripts.inc), [ViridianCity/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/ViridianCity/scripts.inc), [ViridianCity_Mart/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/ViridianCity_Mart/scripts.inc), [PalletTown_ProfessorOaksLab/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/PalletTown_ProfessorOaksLab/scripts.inc), [PalletTown_RivalsHouse/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/PalletTown_RivalsHouse/scripts.inc), [Route22/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/Route22/scripts.inc), [ViridianForest/map.json](https://github.com/pret/pokefirered/blob/master/data/maps/ViridianForest/map.json), [PewterCity_Gym/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/PewterCity_Gym/scripts.inc), [PewterCity/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/PewterCity/scripts.inc), [Route3/map.json](https://github.com/pret/pokefirered/blob/master/data/maps/Route3/map.json), [Route4/map.json](https://github.com/pret/pokefirered/blob/master/data/maps/Route4/map.json), [Route4_PokemonCenter_1F/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/Route4_PokemonCenter_1F/scripts.inc), [MtMoon_1F/map.json](https://github.com/pret/pokefirered/blob/master/data/maps/MtMoon_1F/map.json), [MtMoon_B1F/map.json](https://github.com/pret/pokefirered/blob/master/data/maps/MtMoon_B1F/map.json), [MtMoon_B2F/map.json](https://github.com/pret/pokefirered/blob/master/data/maps/MtMoon_B2F/map.json), [CeruleanCity/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/CeruleanCity/scripts.inc), [CeruleanCity_Gym/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/CeruleanCity_Gym/scripts.inc), [VermilionCity_Gym/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/VermilionCity_Gym/scripts.inc), [Route24/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/Route24/scripts.inc), [Route25_SeaCottage/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/Route25_SeaCottage/scripts.inc), [UndergroundPath_NorthEntrance/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/UndergroundPath_NorthEntrance/scripts.inc), [ingame_trades.h](https://github.com/pret/pokefirered/blob/master/src/data/ingame_trades.h), [trade_scene.c](https://github.com/pret/pokefirered/blob/master/src/trade_scene.c), [Route2_EastBuilding/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/Route2_EastBuilding/scripts.inc), [Route15_WestEntrance_2F/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/Route15_WestEntrance_2F/scripts.inc), [Route16/map.json](https://github.com/pret/pokefirered/blob/master/data/maps/Route16/map.json), [FuchsiaCity/map.json](https://github.com/pret/pokefirered/blob/master/data/maps/FuchsiaCity/map.json), [FuchsiaCity_House3/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/FuchsiaCity_House3/scripts.inc), [TwoIsland_House/scripts.inc](https://github.com/pret/pokefirered/blob/master/data/maps/TwoIsland_House/scripts.inc)
