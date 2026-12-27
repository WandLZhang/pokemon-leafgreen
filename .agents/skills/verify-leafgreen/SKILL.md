---
name: verify-leafgreen
description: Run the narrow parallel read-only ROM and prose verification audit on Pokemon LeafGreen docs, then apply every verified fix immediately.
---

Follow the full audit protocol in [verify.md](../../../.claude/commands/verify.md).

1. Dispatch the four narrow read-only agents (Move data & mechanics, Learnsets & HMs, Rosters/LeafGreen encounters/item gates, Writing & sequence) in parallel.
2. Require verbatim quotes, precise `pret/pokefirered` locators, and a `COULD NOT VERIFY` section from every agent.
3. Verify each reported finding directly against `pret/pokefirered` before editing.
4. Apply every confirmed fix to `README.md` and `reference.md` in place (never hand back a to-do list).
5. Run `python3 scripts/check_repo.py` to confirm zero lint, link, secret, or attribution errors, then commit and push.
