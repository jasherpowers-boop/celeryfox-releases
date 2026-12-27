"""Lists the old plugin releases and, when confirmed, deletes them together with their tags.

The newest version of every plugin always stays. So do drafts, pre-releases and anything whose tag isn't
"<plugin>-vX.Y.Z". If a plugin's newest release has no download files yet, the newest one that has some stays too.

Environment: GITHUB_REPOSITORY, GH_TOKEN, CONFIRM ("" = only list, "DELETE" = delete),
GITHUB_STEP_SUMMARY (optional: file that gets the report shown on the run's page).
"""
import json
import os
import re
import subprocess
import sys
import time

TAG = re.compile(r"([A-Za-z0-9]+)-v(\d+(?:\.\d+)*)")


def split_releases(releases):
    """Returns ({plugin: [releases that stay]}, [releases to delete]), both sorted by plugin, newest first."""
    plugins = {}
    for r in releases:
        m = TAG.fullmatch(r["tag_name"])
        if m and not r["draft"] and not r["prerelease"]:
            version = tuple(int(n) for n in m[2].split("."))
            plugins.setdefault(m[1], []).append((version, r))

    keep, delete = {}, []
    for name in sorted(plugins, key=str.lower):
        newest_first = [r for _, r in sorted(plugins[name], key=lambda p: p[0], reverse=True)]
        stay = [newest_first[0]]
        if not newest_first[0]["assets"]:
            stay += [r for r in newest_first if r["assets"]][:1]
        keep[name] = stay
        delete += [r for r in newest_first if r not in stay]
    return keep, delete


def gh(*args):
    return subprocess.run(["gh", "api", *args], check=True, capture_output=True, text=True, encoding="utf-8").stdout


def delete_release(repo, release):
    gh("-X", "DELETE", f"repos/{repo}/releases/{release['id']}")
    gh("-X", "DELETE", f"repos/{repo}/git/refs/tags/{release['tag_name']}")


def table(keep, delete, last_column):
    lines = [f"| Plugin | Stays | {last_column} |", "|---|---|---|"]
    for name, stay in keep.items():
        versions = lambda rs: ", ".join(r["tag_name"].rpartition("-")[2] for r in rs) or "nothing"
        old = [r for r in delete if TAG.fullmatch(r["tag_name"])[1] == name]
        lines.append(f"| {name} | {versions(stay)} | {versions(old)} |")
    return "\n".join(lines)


def report(text):
    print(text)
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(text + "\n")


def main():
    repo = os.environ["GITHUB_REPOSITORY"]
    confirm = os.environ.get("CONFIRM", "").strip()
    if confirm and confirm.upper() != "DELETE":
        report("## Nothing was deleted\n\nThe box has to say `DELETE`, or be empty to only see the list.")
        return 1

    pages = json.loads(gh("--paginate", "--slurp", f"repos/{repo}/releases?per_page=100"))
    keep, delete = split_releases([r for page in pages for r in page])

    if not delete:
        report("## Nothing to clean up\n\nOnly the newest version of each plugin is here.")
        return 0
    if not confirm:
        report(f"## {len(delete)} old releases can be deleted\n\nNothing has been deleted yet. To delete them, "
               "run this again and type `DELETE` in the box.\n\n" + table(keep, delete, "Would be deleted"))
        return 0

    deleted, failed = [], []
    for r in delete:
        try:
            delete_release(repo, r)
            deleted.append(r)
            print("deleted", r["tag_name"])
        except subprocess.CalledProcessError as e:
            failed.append(f"- {r['tag_name']}: {e.stderr.strip()}")
        time.sleep(0.5)  # GitHub asks for a pause between changes
    report(f"## Deleted {len(deleted)} old releases\n\n" + table(keep, deleted, "Deleted"))
    if failed:
        report("\n### Not fully deleted\n\nRun this again to retry.\n\n" + "\n".join(failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
