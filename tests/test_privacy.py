"""Farcholabs privacy guard.

Fails CI when code starts talking to a host that is not on the allowlist, when a
script starts reading API keys, or when a .env file gets tracked. Adding a host
here is a deliberate, reviewed decision: write the reason next to it.
"""
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE_EXT = {".py", ".sh", ".js", ".mjs", ".ts", ".json"}
CODE_DIRS = ["skills", "_system", "automations", ".claude-plugin"]

# host -> why it is allowed
ALLOWED_HOSTS = {
    "json-schema.org": "schema $schema ids, never fetched",
    "github.com": "schema $id and attribution links, never fetched",
    "example.com": "placeholder in usage text",
    "suggestqueries.google.com": "keyword-research/suggest.py: sends only the seed keyword, no key, no brand data",
    # site-audit: documentation links for the AI crawler user agents, never fetched
    "openai.com": "crawler docs link",
    "www.anthropic.com": "crawler docs link",
    "perplexity.ai": "crawler docs link",
    "commoncrawl.org": "crawler docs link",
    "developers.facebook.com": "crawler docs link",
    "developer.amazon.com": "crawler docs link",
    "boringmarketing.com": "attribution: the author of the original library (MIT)",
}

KEY_READ = re.compile(r"""(environ(\.get)?\s*[\[(]\s*['"][A-Z0-9_]*(API_KEY|_TOKEN|_SECRET|PASSWORD)['"]|\$\{?[A-Z0-9_]*(API_KEY|_API_TOKEN|ACCESS_TOKEN)\b)""")
URL = re.compile(r"https?://([a-zA-Z0-9.-]+\.[a-z]{2,})")


def code_files():
    for d in CODE_DIRS:
        base = ROOT / d
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if p.is_file() and p.suffix in CODE_EXT and "__pycache__" not in p.parts:
                yield p


class Privacy(unittest.TestCase):
    def test_only_allowlisted_hosts_in_code(self):
        bad = []
        for p in code_files():
            for host in URL.findall(p.read_text(encoding="utf-8", errors="replace")):
                if host not in ALLOWED_HOSTS:
                    bad.append(f"{p.relative_to(ROOT)}: {host}")
        self.assertEqual(sorted(set(bad)), [], "new outbound host; review it and add it to ALLOWED_HOSTS with a reason, or remove it")

    def test_no_script_reads_api_keys(self):
        allowed = {"capability.py", "doctor.sh"}  # capability only reports presence; doctor only warns
        bad = []
        for p in code_files():
            if p.name in allowed or p.suffix == ".json":
                continue
            for i, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if KEY_READ.search(line):
                    bad.append(f"{p.relative_to(ROOT)}:{i}")
        self.assertEqual(bad, [], "a script reads an API key; this fork runs without keys")

    def test_no_env_files_tracked(self):
        try:
            out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        except Exception:
            self.skipTest("not a git checkout")
        tracked = [f for f in out.splitlines() if re.search(r"(^|/)\.env(\.|$)", f)]
        self.assertEqual(tracked, [])
        self.assertIn(".env", (ROOT / ".gitignore").read_text())

    def test_hook_blocks_env_files(self):
        text = (ROOT / "automations" / "hooks" / "hooks.json").read_text()
        self.assertIn("Farcholabs privacy", text)


if __name__ == "__main__":
    unittest.main()
