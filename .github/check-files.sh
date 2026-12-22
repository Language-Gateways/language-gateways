#!/bin/sh
# Fails if a file that must never be in this public repository is tracked.
bad=$(git ls-files | grep -iE '(^|/)\.env($|\.)|\.(wav|m4a|mp3|mp4|pem|p12|db|sqlite)$|^Sessions/|^sessions-private/|client_secret.*\.json$' \
  | grep -vE '(^|/)\.env\.example$|^learn-the-script/site/data/word-morphology\.db$|^learn-the-script/site/audio/(human|phonemes)/[^/]+\.mp3$')
if [ -n "$bad" ]; then echo "These files must not be committed:"; echo "$bad"; exit 1; fi
# Things that look like real keys. Prints file names only, never the value.
hits=$(git grep -IlE 're_[A-Za-z0-9]{8}_[A-Za-z0-9]{16,}|sk-ant-[A-Za-z0-9_-]{20,}|GOCSPX-[A-Za-z0-9_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|eyJ[A-Za-z0-9_-]{20,}\.eyJ[A-Za-z0-9_-]{60,}\.[A-Za-z0-9_-]{20,}' -- . ':!.github/check-files.sh' ':!site/assets/config.js')
if [ -n "$hits" ]; then echo "Possible secret in:"; echo "$hits"; exit 1; fi
# site/assets/config.js is published to every visitor: it may hold the public "anon" key and nothing stronger.
python3 - <<'PY' || exit 1
import base64, json, pathlib, re, sys
p = pathlib.Path("site/assets/config.js")
for token in re.findall(r"eyJ[\w-]+\.eyJ[\w-]+\.[\w-]+", p.read_text() if p.exists() else ""):
    part = token.split(".")[1]
    role = json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4))).get("role")
    if role != "anon":
        sys.exit("site/assets/config.js holds a key that is not the public anon key")
PY
echo "No private files or keys found."
