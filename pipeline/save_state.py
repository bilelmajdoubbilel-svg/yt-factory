"""Saves what a robot run wrote (state/, content/) on main, also while other channels save at the same moment.

  python3 pipeline/save_state.py "Publish log: hockey"

Every channel writes files of its own; two are shared: state/published.json (a list) and state/render-fails.json (a dictionary).
No rebase, so no conflicts: take the newest main, put this run's own changes on top (new list entries, changed keys, whole files
of its own), push, and start again when somebody else was faster. The log must never get lost: tomorrow's run reads from it what is
already on YouTube, and a missing line would mean the same video twice.
"""
import json, random, subprocess, sys, tempfile, time
from pathlib import Path

SHARED = {"state/published.json": list, "state/render-fails.json": dict}


def git(*a, check=True, raw=False):
    r = subprocess.run(["git", *a], capture_output=True)
    if check and r.returncode:
        raise RuntimeError(f"git {' '.join(a)}: {r.stderr.decode(errors='replace')[-400:]}")
    return r.stdout if raw else r.stdout.decode(errors="replace").strip()


def show(ref, path):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def merged(path, base, mine, theirs):
    kind = SHARED[path]
    b, m, t = (json.loads(x) if x else kind() for x in (base, mine, theirs))
    if kind is list:
        out = t + [e for e in m if e not in b and e not in t]
    else:
        out = {k: v for k, v in t.items() if not (k in b and k not in m)}
        out.update({k: v for k, v in m.items() if b.get(k) != v})
    return (json.dumps(out, indent=1) + ("\n" if (mine or b"").endswith(b"\n") else "")).encode()


def three_way(path, base, mine, theirs):
    """The same file changed here and on main in the meantime: both changes, and where they touch the same lines main wins."""
    if theirs is None or theirs == base or theirs == mine:
        return mine
    with tempfile.TemporaryDirectory() as d:
        names = []
        for n, data in (("theirs", theirs), ("base", base or b""), ("mine", mine)):
            names.append(f"{d}/{n}")
            Path(names[-1]).write_bytes(data)
        r = subprocess.run(["git", "merge-file", "-p", "--ours", *names], capture_output=True)
    try:
        if path.endswith(".json"):
            json.loads(r.stdout)
        return r.stdout
    except ValueError:
        print(f"::warning::{path}: main and this run changed the same lines, main's version is kept", file=sys.stderr)
        return theirs


def main():
    message, base = sys.argv[1], git("rev-parse", "HEAD")
    git("add", "state", "content")
    changed = [x.split("\t") for x in git("diff", "--cached", "--no-renames", "--name-status").splitlines() if x]
    if not changed:
        return print("nothing new to save")
    git("commit", "-q", "-m", message)
    mine = git("rev-parse", "HEAD")
    for n in range(12):
        try:
            git("fetch", "-q", "origin", "main")
            git("reset", "-q", "--hard", "FETCH_HEAD")
            for how, path in changed:
                if how == "D":
                    git("rm", "-q", "--ignore-unmatch", "--", path)
                    continue
                data = show(mine, path)
                if path in SHARED:
                    data = merged(path, show(base, path), data, show("HEAD", path))
                else:
                    data = three_way(path, show(base, path), data, show("HEAD", path))
                Path(path).parent.mkdir(parents=True, exist_ok=True)
                Path(path).write_bytes(data)
                git("add", "--", path)
            if not git("diff", "--cached", "--name-only"):
                return print("already saved")
            git("commit", "-q", "-m", message)
            git("push", "-q", "origin", "HEAD:main")
            return print(f"saved {len(changed)} files" + (f" at try {n + 1}" if n else ""))
        except RuntimeError as e:
            print(str(e).splitlines()[0][:200], file=sys.stderr)
            time.sleep(random.uniform(1, 4 + 3 * n))
    git("reset", "-q", "--hard", mine)
    raise SystemExit("the log could not be saved: add these videos to state/published.json by hand before the next run\n"
                     + (show(mine, "state/published.json") or b"").decode()[-1500:])


if __name__ == "__main__":
    main()
