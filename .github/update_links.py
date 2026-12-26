"""Points every "Latest download" link in README.md's table at that plugin's newest release.

Reads the output of `gh api .../releases` (one "tag<TAB>draft<TAB>prerelease" line per release) from stdin.
A new row can use either link form below; the plugin's name in the link must match its release tags
("<name>-vX.Y.Z"):
    .../releases?q=<name>&expanded=true     or     .../releases/tag/<name>-vX.Y.Z
"""
import re
import sys

BASE = "https://github.com/jasherpowers-boop/celeryfox-releases/releases"
LINK = re.compile(r"\[[^\]]*\]\(" + re.escape(BASE) + r"(?:\?q=([A-Za-z0-9]+)[^)]*|/tag/([A-Za-z0-9]+)-v[0-9.]+)\)")

newest = {}
for line in sys.stdin:
    tag, draft, prerelease = line.rstrip("\n").split("\t")
    m = re.fullmatch(r"([A-Za-z0-9]+)-v(\d+(?:\.\d+)*)", tag)
    if not m or draft == "true" or prerelease == "true":
        continue
    version = tuple(int(n) for n in m[2].split("."))
    newest[m[1]] = max(newest.get(m[1], ()), version)

if not newest:
    sys.exit("No releases found, README.md left as it was.")


def point_at_newest(m):
    name = m[1] or m[2]
    if name not in newest:
        print(f"warning: no release found for {name}, link left as it was")
        return m[0]
    v = "v" + ".".join(map(str, newest[name]))
    return f"[{v}]({BASE}/tag/{name}-{v})"


with open("README.md", encoding="utf-8", newline="") as f:
    old = f.read()
new = "".join(LINK.sub(point_at_newest, line) if line.startswith("| ") else line for line in old.splitlines(keepends=True))
if new != old:
    with open("README.md", "w", encoding="utf-8", newline="") as f:
        f.write(new)
print("README.md updated" if new != old else "README.md already up to date")
