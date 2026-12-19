# Instructions for any AI coding tool or person working on Flourishing in Diversity (FiD)

This file is the entry point for tools that read `AGENTS.md` (for example ChatGPT/Codex). Claude reads `CLAUDE.md`.
**The working rules live in `docs/DEVELOPMENT.md`: read it first and follow it.** Product and content decisions are in
`CLAUDE.md`, which applies to every tool.

## Non-negotiables

1. **Work on a branch (`fid/<topic>`) and open a pull request** into `railway-migration` (production). Never push to it.
2. **Never serve `site/` with a plain web server:** its `config.js` points at production. Use `python3 run-local.py`.
3. **Test on staging (`fid-staging`) before merging.** Say what you tested and what you did not.
4. **No secrets, gated content or personal data in the repo.** It is public.
5. **Never use production keys, variables or data** locally or in staging.
6. British English.
