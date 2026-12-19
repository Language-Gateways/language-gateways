#!/usr/bin/env python3
"""Run the FiD site locally: http://localhost:8020

The committed site/assets/config.js points at PRODUCTION, so never serve site/ with a plain web server.
This serves the same files but swaps in the staging backend from .env (see .env.example).
With no .env settings the site runs disconnected ("not connected" banner): fine for layout work.
"""
import http.server, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
env = {}
if (ROOT / ".env").exists():
    for line in (ROOT / ".env").read_text().splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            key, value = line.split("=", 1)
            env[key.strip()] = value.strip().strip("\"'")

url, anon = env.get("STAGING_AUTH_URL", "").rstrip("/"), env.get("STAGING_ANON_KEY", "")
production = re.search(r"SUPABASE_URL = '([^']+)'", (ROOT / "site/assets/config.js").read_text())
if url and production and url == production.group(1).rstrip("/"):
    sys.exit("Refusing to start: STAGING_AUTH_URL is the production address.")
if bool(url) != bool(anon):
    sys.exit("Set both STAGING_AUTH_URL and STAGING_ANON_KEY in .env, or neither.")
config = (f"export const SUPABASE_URL = {json.dumps(url or 'https://YOUR-PROJECT-REF.invalid')};\n"
          f"export const SUPABASE_ANON_KEY = {json.dumps(anon or 'none')};\n").encode()


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT / "site"), **kwargs)

    def send_head(self):
        # Any spelling of the path that resolves to config.js gets the local version, never the file.
        target = pathlib.Path(self.translate_path(self.path))
        if target.exists() and target.samefile(ROOT / "site/assets/config.js"):
            self.send_response(200)
            self.send_header("Content-Type", "text/javascript")
            self.send_header("Content-Length", str(len(config)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            import io
            return io.BytesIO(config)
        return super().send_head()


port = int(env.get("PORT", "8020"))
print(f"FiD on http://localhost:{port} ({'staging: ' + url if url else 'not connected to a backend'})", flush=True)
http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
