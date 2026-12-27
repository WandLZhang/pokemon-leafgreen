---
description: Audit this repo's LeafGreen facts and prose with narrow parallel read-only agents, then fix what they find
---

Audit this repo for factual, version, and prose errors, then fix everything the audit finds.

Dispatch the four narrow agents below in parallel. Every agent is **read-only** and reports findings only. Narrow scope prevents wide-fetch stalls. When all four return, verify every reported discrepancy against `pret/pokefirered` yourself, apply every confirmed fix, run `python3 scripts/check_repo.py`, commit, and push. Reporting without fixing isn't finishing.

There is no game-engine code here on purpose. Verify numbers by querying `pret/pokefirered` directly in throwaway scripts, never by building a recommendation tool.

## Output contract, every agent

A numbered list, most severe first. Each finding gives:

1. File and line number
2. The text as it currently reads, quoted verbatim
3. What is correct, backed by a verbatim quote and precise locator
4. The primary source URL checked (`https://raw.githubusercontent.com/pret/pokefirered/master/...`)

End with a **COULD NOT VERIFY** section (even if empty) and one short paragraph naming what checked out. Don't report a claim that checks out. Don't edit any file.

## Failure modes to hunt

Name all five in every agent prompt. They cause nearly every error in Gen 3 LeafGreen docs.

1. **FireRed vs LeafGreen mix-up.** Always read `_LeafGreen` encounter entries in `src/data/wild_encounters.json`, never `_FireRed`. LeafGreen exclusives (Bellsprout, Sandshrew, Vulpix, Slowpoke, Staryu, Pinsir, Magmar) and swapped rates (Route 3 Nidoran female 14% / male 1%; Viridian Forest Metapod 10% / Kakuna 5%) differ from FireRed.
2. **Gen 1 Red/Blue contamination.** FRLG changes early rosters, moves, and routes: Brock's Onix has Rock Tomb instead of Bide; Route 22 has no Nidoran; Bulbasaur learns Vine Whip at 10 instead of 13; Move Deleter is in Fuchsia City (west of the Pokemon Center) and Move Maniac is on Two Island; Koga's Koffing and Weezing have Levitate.
3. **Emerald/RSE contamination.** FRLG has the Vs. Seeker in Vermilion Pokemon Center, puts Exp. Share on Route 15 for 50 owned species, maps badges to Flash/Cut/Fly/Strength/Surf/Rock Smash/Waterfall in order (no HM08 Dive), and blocks cross-gen evolutions until the National Dex (Hall of Fame + 60 Kanto species owned + One Island visit).
4. **Gen 4+ drift.** Gen 3 splits physical and special by type, not by move. TMs are single use. Move numbers differ (Tackle 35/95, Vine Whip 35/10 PP, Giga Drain 60/5 PP, Razor Leaf 55/95).
5. **Evolution-shifts-move traps.** Check every milestone table row against the evolution level. If a Pokemon evolves before a level-up move, check whether the evolved form delays or drops that move (for example, Bulbasaur evolves at 16, pushing Razor Leaf from 20 to 22; Raichu learns no level-up moves after Thunder Stone).

## Agents

**A. Move data and Gen 3 mechanics.** Scope: "Rules that break modern and Gen 1 advice" and "Move data" in `reference.md`. Verify every move's type, power, accuracy, PP, priority, and effect against `pret/pokefirered` `src/data/battle_moves.h`, `src/battle_util.c`, `src/party_menu.c`, and `src/pokemon.c`.

**B. Learnsets, evolutions, and HM compatibility.** Scope: "Learnsets" and "HM compatibility" in `reference.md`, plus party moves and level notes in `README.md`. Cross-check every level, move, evolution condition, and HM flag against `src/data/pokemon/level_up_learnsets.h`, `src/data/pokemon/evolution.h`, and `src/data/pokemon/tmhm_learnsets.h`. Flag any milestone row whose level is past the species's evolution level without labeling the shift.

**C. Gym rosters, LeafGreen encounters, and item gates.** Scope: "Route ahead", "Locked, come back later", "Gym 1" (or active gym), and "Gym answers" in `README.md`; "Gym leaders", "Wild locations (LeafGreen)", and "Item chain" in `reference.md`. Verify every trainer roster, held item, potion count, payout, LeafGreen encounter rate/level, and item trigger against `src/data/trainers.h`, `src/data/trainer_parties.h`, `src/data/wild_encounters.json` (`_LeafGreen`), and `data/maps/*/scripts.inc`.

**D. Writing, pruning, and sequence check.** Scope: `README.md` and `reference.md`. Run `python3 scripts/check_repo.py` and read both files end to end. Check: contract negatives only (`can't`, `don't`, `isn't`), full forms for non-negative contractions (`it is`, `that is`, `there is`), ASD-STE100 active present tense, no `~`, no `exact`/`exactly`, no `guard`/`guarded`, American spelling, no AI slop, beaten gyms and cleared routes pruned, and "Route ahead" steps ordered without contradicting locked gates. Report file, line, current text, and concrete rewrite.
