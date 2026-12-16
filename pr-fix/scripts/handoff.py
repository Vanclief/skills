#!/usr/bin/env python3
"""Bind review evidence to one live GitHub PR. Never fetch, push or edit a checkout."""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def commit(sha):
    require(re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", sha), "Use full commit SHAs")
    require(git("rev-parse", "--verify", sha + "^{commit}") == sha, "Missing commit")
    return sha


def tree(sha):
    return git("rev-parse", commit(sha) + "^{tree}")


def integration(base, head):
    result = subprocess.run(["git", "merge-tree", "--write-tree", base, head],
                            stdout=subprocess.PIPE, text=True)
    require(result.returncode in (0, 1), "Could not compute integration tree")
    return result.stdout.splitlines()[0] if result.returncode == 0 else None


def live(url):
    require(url.startswith("https://"), "Supply the canonical PR URL")
    fields = "url,state,headRepository,headRefName,headRefOid,baseRefName,baseRefOid"
    data = json.loads(subprocess.check_output(["gh", "pr", "view", url, "--json", fields]))
    require(data["url"] == url and data["state"] == "OPEN", "Require this exact open PR")
    repo = (data["headRepository"] or {}).get("nameWithOwner")
    require(repo and data["baseRefName"] and data["headRefName"], "Missing PR branch")
    identity = dict(url=url, repo=repo, ref="refs/heads/" + data["headRefName"],
                    target=data["baseRefName"])
    return identity, data["baseRefOid"], data["headRefOid"]


def save(path, key, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    # Immutable names keep the previous record usable across an interrupted write.
    for sha in pins(data):
        git("update-ref", f"refs/pr-skills/{key}/{sha}", commit(sha))
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as tmp:
        json.dump(data, tmp)
    os.replace(tmp.name, path)


def pins(data):
    return {data[k] for k in ("head", "base", "candidate", "onto") if k in data}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("start", "record", "status", "prepare"):
        sub = commands.add_parser(action)
        sub.add_argument("url")
        if action in ("record", "prepare"):
            sub.add_argument("base", type=commit)
            sub.add_argument("head", type=commit)
            sub.add_argument("--notes", required=True)
        if action == "prepare":
            sub.add_argument("folded", type=commit)
            sub.add_argument("candidate", type=commit)
            sub.add_argument("--review", choices=["pair", "full"])
            sub.add_argument("--fixed", type=commit, help="Reviewed local repairs before refolding")
    args = parser.parse_args()
    identity, base, head = live(args.url)
    key = hashlib.sha256(args.url.encode()).hexdigest()
    common = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir"))
    path = common / "pr-skills" / (key + ".json")

    if args.action == "start":
        save(path, key, {"started": identity})
        print(f"Review started. Keep the round log at {path.with_suffix('.log')}")
        return
    if args.action in ("record", "prepare"):
        require((args.base, args.head) == (base, head), "PR tips changed. Stop and refresh")
        require(args.notes.strip(), "Supply check results and decisions")
    require(path.exists(), "Missing review. Run pr-fix")
    data = json.loads(path.read_text())
    if args.action == "record":
        require(data.get("started") == identity, "Missing start or PR identity changed")
        data = dict(pr=identity, head=head, base=base, fork_point=git("merge-base", base, head),
                    tree=tree(head), integration=integration(base, head), notes=args.notes)
        save(path, key, data)
        print(path)
        return

    require(data.get("pr") == identity, "Incomplete review or retargeted PR. Run pr-fix")
    for sha in pins(data):
        require(git("rev-parse", "--verify", f"refs/pr-skills/{key}/{commit(sha)}") == sha,
                "Recovery ref mismatch. Stop")
    require(tree(data["head"]) == data["tree"], "Reviewed tree mismatch")
    if data.get("candidate") == head:
        require(args.action == "status", "Already published. Check gates only")
        state = "published" if base == data["onto"] else "published-base-moved"
    else:
        require(head == data["head"], "Remote head moved. Run pr-fix")
        state = "reviewed"
        if args.action == "prepare":
            require(tree(args.folded) == data["tree"], "Fold changed the reviewed tree")
            require(git("merge-base", base, args.candidate) == base, "Candidate missing target")
            require(tree(args.candidate) != tree(base), "No PR changes remain on the target")
            require(not git("rev-list", "--merges", base + ".." + args.candidate),
                    "Candidate history is not linear")
            expected = integration(base, head)
            if base == data["base"]:
                require(expected == data["integration"], "Integration result changed. Run pr-fix")
            if args.fixed:
                require(args.review == "full" and tree(args.fixed) == tree(args.candidate),
                        "Local repairs need full review and an identical refold")
            elif expected is None or expected != tree(args.candidate) or base != data["base"]:
                require(args.review, "Changed integration needs independent review")
            data.update(candidate=args.candidate, onto=base, checks=args.notes, review=args.review)
            save(path, key, data)
        if "candidate" in data:
            state = "prepared" if base == data["onto"] else "prepared-base-moved"
            if data["candidate"] == head and state == "prepared":
                state = "published"
    print(json.dumps(dict(data, state=state, current_base=base, remote_head=head), indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError, TypeError) as error:
        sys.exit(f"Cannot verify PR handoff: {error}")
