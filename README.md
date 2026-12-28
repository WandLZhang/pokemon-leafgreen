# Pokemon LeafGreen run

Pokemon LeafGreen on GBA. Starter: Bulbasaur.

Game data: [reference.md](reference.md). Save-state RNG debugging: [rng-debugging.md](rng-debugging.md). Repo rules and audit workflow: [CLAUDE.md](CLAUDE.md).

## Progress

- **Badges:** None
- **Position:** Viridian City, Bulbasaur lv7
- **Next gym:** Brock, Pewter City, Rock

## Route ahead

1. **Viridian City Mart → Pallet Town → Oak's Lab.** If you haven't picked up **Oak's Parcel**, walk into the Viridian Poke Mart to get it. Deliver it to Oak's Lab in Pallet Town for the **Pokedex** and **5 Poke Balls**. Stop next door at your rival's house and talk to Daisy for the **Town Map**. If you missed the free **Potion** on Route 1, talk to the Poke Mart clerk there.
2. **Back to Viridian City.** The old man moves off the north road and gives you the **Teachy TV**. The Poke Mart opens with Poke Balls, Potions, Antidotes, and Paralyze Heals. Buy extra Poke Balls and 2-3 Antidotes before Viridian Forest.
3. **Optional Route 22 (west of Viridian City).**
   - Catch **Mankey** (45%, lv2-5) for early Fighting coverage (Low Kick 6, Karate Chop 11). Catch **Spearow** (10%, lv3-5) for a fast Fly carrier later. Nidoran doesn't spawn on Route 22 in LeafGreen.
   - An optional rival fight waits at the western gate after you get the Pokedex. It stays open until you trigger the Cerulean City rival fight on Nugget Bridge. He sends **Pidgey 9** (Tackle, Sand-Attack) and **Charmander 9** (Scratch, Growl; no Ember in this fight). Leech Seed plus Tackle clears both.
4. **Route 2 → Viridian Forest.**
   - If you want an early Electric type for Misty, catch wild **Pikachu** (5%, lv3-5) in Viridian Forest.
   - Five Bug Catchers carry Weedle, Caterpie, Metapod, and Kakuna (lv6-9). Bulbasaur is Grass/Poison, so Weedle's Poison Sting can't poison it. Other teammates can still take poison.
   - Viridian Forest floor items: Poke Ball, Antidote, and two Potions (plus a hidden Potion and a hidden Antidote).
   - Train Bulbasaur to **lv10** for **Vine Whip** before entering Pewter Gym.
5. **Pewter City → Gym 1 (Brock).** Heal at the Pokemon Center, then sweep Camper Liam and Brock with Bulbasaur's Vine Whip. After the gym, walk east toward Route 3 to get the **Running Shoes** from Oak's Aide.

### Locked, come back later

| Blocked | Needs | Unlocks at |
|---|---|---|
| Viridian City bush Potion and Dream Eater tutor | Cut in the field | Gym 2, Cascade Badge + HM01 from S.S. Anne |
| Pewter Museum back room (Old Amber) | Cut in the field | Gym 2, Cascade Badge + HM01 |
| Cross-gen evolutions (Crobat, Blissey, Steelix) | National Pokedex | Hall of Fame + 60 Kanto species owned + One Island visit |

## Party

| Slot | Name | Species | Lv | Moves | Holding |
|---|---|---|---|---|---|
| 1 | Bulbasaur | Bulbasaur | 7 | Tackle, Growl, Leech Seed | — |

Boxed: none recorded yet.

## Gym 1: Brock, Pewter City

Brock carries no potions. In LeafGreen, Onix knows **Rock Tomb** instead of Bide from Red and Blue.

| Pokemon | Lv | Moves | Vine Whip |
|---|---|---|---|
| Geodude (Rock/Ground) | 12 | Tackle, Defense Curl | **4x** |
| Onix (Rock/Ground) | 14 | Tackle, Bind, Rock Tomb | **4x** |

Reward: Boulder Badge (unlocks Flash in the field), TM39 Rock Tomb, $1,400.

**Bulbasaur sweeps solo.** Train Bulbasaur to lv10 for Vine Whip. Both Geodude and Onix take 4x special Grass damage against low Special Defense. Keep Flying types out against Onix's Rock Tomb.

Gym trainer: Camper Liam (Geodude 10, Sandshrew 11). Vine Whip beats Geodude in one hit and Sandshrew in two.

## Items on hand

None confirmed in bag yet. Record key items and TMs as you collect them (starting with Oak's Parcel from Viridian Mart, then the 5 Poke Balls and Town Map in Pallet Town).

## Training

- **Bulbasaur → Vine Whip at 10.** Priority before Brock.
- **Bulbasaur → Sleep Powder at 15, Ivysaur at 16, Razor Leaf at 22.** Bulbasaur's lv20 Razor Leaf shifts to lv22 once it evolves into Ivysaur.
- **Keep Cut off Bulbasaur if possible.** Give Cut to Paras (Mt. Moon), Nidoran (Route 3), or Diglett (Diglett's Cave). Bulbasaur then keeps Grass moves, Sleep Powder, and Leech Seed.

## Gym answers

| Gym | Type | Answer |
|---|---|---|
| 1 Brock | Rock | Bulbasaur (Vine Whip) |
| 2 Misty | Water | Ivysaur; Pikachu backup |
| 3 Lt. Surge | Electric | Diglett or Dugtrio (Diglett's Cave), or Nidoqueen/Nidoking; Ivysaur resists Electric |
| 4 Erika | Grass | Fearow, Vulpix/Ninetales (LeafGreen exclusive), or Kadabra |
| 5 Koga | Poison | Kadabra or Slowbro/Starmie (LeafGreen exclusives). Avoid Ground leads: both Koffing and Weezing have Levitate |
| 6 Sabrina | Psychic | Snorlax (Body Slam, Shadow Ball) or physical Fearow/Gyarados |
| 7 Blaine | Fire | Starmie, Slowbro, Lapras, or Gyarados (Surf) |
| 8 Giovanni | Ground | Venusaur and a Surf user |

## Decisions made

- **LeafGreen version exclusives to plan around:** Staryu/Starmie, Slowpoke/Slowbro, Vulpix/Ninetales, Bellsprout, Sandshrew, Pinsir, and Magmar. Ekans, Oddish, Growlithe, Psyduck, Shellder, Scyther, and Electabuzz are FireRed-only.
- **Route 3 Nidoran rate flips in LeafGreen:** Nidoran female is 14% and Nidoran male is 1% (FireRed swaps those odds). Both learn Double Kick at 12, evolve into Nidorina or Nidorino at 16, and then take a Moon Stone (use it before lv22 to keep Body Slam or Thrash).
- **Spearow beats Pidgey for Fly.** Fearow arrives at lv20 with 90 Attack and 100 Speed. Pidgey waits until lv36 for Pidgeot (80 Attack, 91 Speed).
- **Wait until lv26 to evolve Pikachu** unless you use TM24 Thunderbolt. Raichu learns no moves by leveling up after evolving (the Two Island Move Maniac can still teach Thunderbolt at lv1).
