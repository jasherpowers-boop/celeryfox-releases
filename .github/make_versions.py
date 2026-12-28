"""Writes versions.json: every plugin's newest version, read by the plugins to show their update dot.

Reads the releases from stdin, one JSON object per line:
    {"tag": "MultiCOMP-v1.15.0", "draft": false, "prerelease": false, "url": "...", "body": "...", "files": ["..."]}

Windows and Mac are listed apart, each with the newest release that has an installer for it, so nobody is told
about a version they can't install yet. A suite also lists the version of each plugin in it, taken from the
"- <Plugin> vX.Y.Z" lines in its release notes.

Plugins people already have installed read this file: add to its layout, but never rename or remove anything.
"""
import json
import re
import sys

INSTALLERS = {"windows": "-Windows-Setup.exe", "mac": "-Mac.pkg"}


def whats_new(body):
    line = body.strip().split("\n", 1)[0].strip()
    return re.sub(r"^What's new in [^:]*:\s*", "", line)


products = {}
for line in sys.stdin:
    r = json.loads(line)
    m = re.fullmatch(r"([A-Za-z0-9]+)-v(\d+(?:\.\d+)*)", r["tag"])
    if not m or r["draft"] or r["prerelease"]:
        continue
    name, version = m.groups()
    body = (r["body"] or "").replace("\r\n", "\n")
    entry = {"version": version, "page": r["url"], "whatsNew": whats_new(body)}
    plugins = dict(re.findall(r"^- (\S+) v(\d+(?:\.\d+)*)\s*$", body, re.M))
    if plugins:
        entry["plugins"] = plugins
    for system, ending in INSTALLERS.items():
        if not any(f.endswith(ending) for f in r["files"]):
            continue
        known = products.setdefault(name, {}).get(system)
        if known is None or [int(n) for n in version.split(".")] > [int(n) for n in known["version"].split(".")]:
            products[name][system] = entry

if not products:
    sys.exit("No releases found, versions.json left as it was.")

with open("versions.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump({"format": 1, "products": products}, f, indent=1, sort_keys=True, ensure_ascii=False)
    f.write("\n")
print(f"versions.json: {len(products)} products")
