# Developing Flourishing in Diversity (FiD)

## Branches

| Branch | Use |
|---|---|
| `railway-migration` | **Production** (fid.languagegateways.com). Merge PRs only when Tim approves. |
| `fid-staging` | Staging. Push the same commit here to try it first. |
| `fid/<topic>` | Work in progress; open a PR. |

`main` is the old GitHub Pages and Supabase Cloud version: do not work on it. Whether a merge into `railway-migration`
deploys by itself is not yet confirmed, so treat every merge as a production release.

## How it is built

A static site (`site/`) served by nginx on Railway, talking to a self-hosted Supabase stack on Railway (sign-in,
database, storage, functions), which Learn the Script shares for accounts (`docs/SHARED-ACCOUNTS.md`). Supabase Cloud
has been deleted. In staging, `40-staging-config.sh` writes `config.js` from the Railway variables.

## Running it locally

```bash
python3 run-local.py      # http://localhost:8020
```

- Without a `.env` the site runs **disconnected**: good for layout and copy.
- With the two staging values in `.env` (see `.env.example`) it uses the **staging** backend. Use test accounts only.
  Sign-up and password emails go to the private staging test inbox. Approval and admin emails are switched off.
  Links in emails point at the staging site, not at localhost.
- There is no local database server (no Docker on Tim's Mac). Check database changes with the tests:
  `cd supabase/tests && npm install && npm test`. Add checks whenever a table or policy changes.

## Working agreement (any tool, any person)

1. Branch from `railway-migration` and open a pull request into it.
2. Try the change on staging before production, and say in the pull request what was and was not tested.
3. Never copy production keys, variables or data into local files or staging. Never load session content
   (`pipeline/load_session.py`) into production from an experiment.
4. Database changes: add a migration in `supabase/migrations/`, extend the tests, apply to staging first.
5. Never commit gated content, personal data or secrets. The repo is public.
