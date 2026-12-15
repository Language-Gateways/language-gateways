# Developing Learn the Script

## Branches and deploys

| Branch | Deploys to | Use |
|---|---|---|
| `learn-the-script` | **Production**: the Railway service `Learn-the-Script-Shared` deploys it on every merge (see below) | Merge PRs here only when Tim approves |
| `learn-the-script-staging` | Railway **staging** environment (connected, working) | Try changes online before production |
| `lts/<topic>` | Nothing | Work in progress; open a PR |

Flow: work on `lts/<topic>`, run `./run-local.sh`, push the branch over `learn-the-script-staging` to test online,
then PR into `learn-the-script`.

## Local environment

`./run-local.sh` uses a local SQLite user database (`user_data.dev.db`, git-ignored) and disables email.
Copy nothing from Railway's production variables into `.env`.

## Railway staging (set up Dec 2026)

- Environment `staging`, service source: GitHub repo `language-gateways`, branch `learn-the-script-staging`,
  root directory `/learn-the-script`, builder Railpack (from `railway.json`), no custom build command.
- Own Postgres; `DATABASE_URL` is a reference to it.
- Variables: `APP_BASE_URL` (the staging `.up.railway.app` address), `RESEND_API_KEY` (a separate staging key),
  `ACCOUNT_NOTIFICATION_FROM`, and `EMAIL_DELIVERY_DISABLED=true` unless testing email.
- Deliberately absent: `GOOGLE_CLIENT_*`, `LTS_RELAY_TOKEN` (when set, the server returns 404 to everything except
  `/api/languages`, so the site cannot be opened directly) and `LTS_RELAY_RELEASE`.
- Never attach the production custom domain (`lts.languagegateways.com`) to staging.

## Production (corrected 15 Dec 2026, from Mohammad's email of 14 Dec)

**Merging a PR into `learn-the-script` deploys production.** The service that runs the app is `Learn-the-Script-Shared`
in the Flourishing in Diversity Railway project. It is connected to `timfnash/language-gateways`, branch
`learn-the-script`, and has no custom domain of its own. Its database is `Postgres-9mD-` in the same project.

The public address `lts.languagegateways.com` is attached to an older service, `arabic-mvp 11.5.b` (in the Learn the
Script Railway project, deployed by CLI). From what Mohammad can see, it sits **in front of** `Learn-the-Script-Shared`
(a relay): changes merged to the GitHub branch show up on the public site. That arrangement has not yet been confirmed
in detail, and the domain has not been pointed straight at the real service because sign-in and routing need testing
first. An earlier version of this section said production was deployed only by CLI and was not connected to GitHub:
that was wrong (it described the relay service).

Staging deploys from GitHub on every push to `learn-the-script-staging`.

Do not change the domain, retire `arabic-mvp 11.5.b` or delete the Supabase project until the dependency check in the
plan is done.

Custom domains (GoDaddy DNS, languagegateways.com): `lts` CNAME → `lts.up.railway.app` and `fid` CNAME →
`ped8oq0q.up.railway.app`, each with its `_railway-verify` TXT record. Resend sends from the `send` subdomain.

## People and tools (updated 10 Dec 2026)

- **Tim** works with Claude Code in the Claude desktop app, GitHub through `gh`, on `lts/<topic>` branches in a
  separate local folder (see `CLAUDE.md`).
- **Mohammad** works with **ChatGPT** in its desktop app, connected to GitHub and Railway (his email of 10 Dec; the
  Dec 8 assumption that he used Claude was wrong). 
  He asked for instructions so both setups stay aligned: the working agreement below is meant for either tool.
- Both repos' production and staging branches live in this one repo, `timfnash/language-gateways`:

| App | Production branch | Staging branch |
|---|---|---|
| Learn the Script | `learn-the-script` (production: `Learn-the-Script-Shared`, auto-deployed from this branch) | `learn-the-script-staging` |
| FiD | `railway-migration` | `fid-staging` (connected to Railway staging by Mohammad; not yet checked by Tim) |

## Working agreement (any tool, any person)

1. Branch from the production branch (`lts/<topic>` for LTS) and open a pull request into it. Do not push straight
   to a production branch. GitHub ruleset "Protect LTS production" requires a pull request and blocks force pushes;
   Tim and Mohammad are both on its bypass list (emergencies only).
2. Test on the staging branch/environment before merging to production: push the same commit to
   `learn-the-script-staging`, check the Railway staging site, then merge.
3. Never copy production variables, keys or the production database into local files or staging. Staging has its
   own Postgres and Resend key; local runs use SQLite with email disabled.
4. Say in the pull request what was tested and what was not.
5. Production deploys happen when a PR is merged into `learn-the-script`. Do not deploy by CLI. If you ever must, say in
   the group when, and from which commit.
