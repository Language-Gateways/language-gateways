# Developing Flourishing in Diversity (FiD)

## Branches

The repository is `Language-Gateways/language-gateways` (moved from `timfnash` on 22 December 2026).

| Branch | Use |
|---|---|
| `railway-migration` | **Production** (fid.languagegateways.com). Merge PRs only when Tim approves. |
| `fid-staging` | Staging. Push the same commit here to try it first. |
| `fid/<topic>` | Work in progress; open a PR. |

`main` is the old GitHub Pages and Supabase Cloud version: do not work on it. **Merging into `railway-migration` deploys
production**; pushing to `fid-staging` deploys staging.

## How it is built

A static site (`site/`) served by nginx on Railway, talking to a self-hosted Supabase stack on Railway (sign-in,
database, storage, functions), which Learn the Script shares for accounts (`docs/SHARED-ACCOUNTS.md`). Supabase Cloud
has been deleted. In staging, `40-staging-config.sh` writes `config.js` from the Railway variables.

## Services switched off to save money

Since December 2026, Realtime, Studio, Meta, Supavisor and imgproxy are switched off in Railway, live and staging. This
is on purpose. You do not need them to change, test or deploy the site. Turn one on only if you need it: Studio and Meta
to browse the database in a web screen, Realtime for live updates, imgproxy to resize images, Supavisor for connection
pooling. Details are in the private GitHub Project.

## Running it locally

```bash
python3 run-local.py      # http://localhost:8020
```

- Without a `.env` the site runs **disconnected**: good for layout and copy.
- With the two staging values in `.env` (see `.env.example`) it uses the **staging** backend. Use test accounts only.
  `http://localhost:8020` (index, profile and reset pages) is on staging's allowed return list, so links can come back
  to your machine.
- There is no local database server (no Docker on Tim's Mac). Check database changes with the tests:
  `cd supabase/tests && npm install && npm test`. Add checks whenever a table or policy changes.

## Staging

- Site: https://fid-staging.languagegateways.com (the `fid-web` service in the Railway project **LG Shared Accounts
  Staging**, whose environment is confusingly called `production`). The same project holds `lts-web`, `staging-mail`,
  `fixture-seed` and staging's own sign-in and database services, so do not pause or delete it.
- Email: sign-up and password messages go to `staging-mail` (Mailpit), which has no public address: keep it that way.
  Read it from that service's Console tab in Railway:
  `wget -qO- http://localhost:8025/api/v1/messages` lists messages; `.../api/v1/message/latest` shows the newest.
  Approval and admin emails are switched off (`EMAIL_DELIVERY_DISABLED=true`, no Resend key).
- **Anyone can create an account** (accounts are shared with Learn the Script). FiD access still needs an invitation
  or a join link. To give a test account access, add it to `public.invitations` (church `test-church`, cohort
  `staging-cohort`) and, for the Admin page, to `public.admins`, using `psql` in the Postgres service's Console.
- Checked in December 2026: sign-up, confirmation email, sign-in, course and Admin page. Not tested: Google sign-in on
  the `fid-staging` address, password reset, approval emails.

## Working agreement (any tool, any person)

1. Branch from `railway-migration` and open a pull request into it.
2. Try the change on staging before production, and say in the pull request what was and was not tested.
3. Never copy production keys, variables or data into local files or staging. Never load session content
   (`pipeline/load_session.py`) into production from an experiment. Tim's live load is the one exception that uses a
   production key on his Mac: typed at the loader's hidden prompt, never saved (see `docs/LOADING-SESSIONS.md`).
4. Database changes: add a migration in `supabase/migrations/`, extend the tests, apply to staging first.
5. Never commit gated content, personal data or secrets. The repo is public.
