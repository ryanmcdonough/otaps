"""OTAPS v0.6. Read-only observations for one authorised project. SPDX-License-Identifier: MIT"""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import quote


def instant(value):
    stamp = datetime.fromisoformat(value)
    if stamp.tzinfo is None:
        raise ValueError("Time zone required")
    return stamp.astimezone(timezone.utc)


def timing(dates):
    stamps = sorted(instant(d) for d in dates if d)
    gaps = [(b-a).total_seconds() for a, b in zip(stamps, stamps[1:])]
    return dict(dated=len(stamps), missing=len(dates)-len(stamps),
                first_utc=stamps[0].isoformat() if stamps else None,
                last_utc=stamps[-1].isoformat() if stamps else None,
                span_seconds=sum(gaps) if gaps else None, gaps_seconds=gaps)


def local(path, limit):
    root = Path(path).resolve(strict=True)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="", GIT_TERMINAL_PROMPT="0",
               GIT_OPTIONAL_LOCKS="0", GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)

    def git(*args):
        return subprocess.check_output(
            ["git", "--no-pager", "--no-replace-objects", "-c", "core.fsmonitor=false",
             "-c", "log.showSignature=false", "-C", str(root), *args],
            env=env, timeout=40, stderr=subprocess.DEVNULL).decode("utf-8", "replace")

    if Path(git("rev-parse", "--show-toplevel").strip()).resolve() != root:
        raise ValueError("Use the repository root")
    head = git("rev-parse", "--verify", "HEAD^{commit}").strip()
    rows = git("log", "--first-parent", "--format=%H %aI %cI", "-n", str(limit+1), head).splitlines()
    files = git("ls-tree", "-rz", "--name-only", head).split("\0")
    patterns = {
        "readme": r"README(?:\..+)?", "licence": r"LICEN[CS]E(?:\..+)?",
        "security_policy": r"(?:\.github/|docs/)?SECURITY\.md",
        "owners": r"(?:\.github/|docs/)?CODEOWNERS",
        "workflows": r"\.github/workflows/[^/]+\.ya?ml",
        "dependency_updates": r"\.github/dependabot\.ya?ml|(?:\.github/)?renovate\.json",
        "pull_template": r"(?:\.github/|docs/)?PULL_REQUEST_TEMPLATE(?:\.md|/.+)",
        "issue_templates": r"\.github/ISSUE_TEMPLATE/.+",
        "lockfiles": r"(?:.*/)?(?:package-lock\.json|yarn\.lock|pnpm-lock\.yaml|uv\.lock|poetry\.lock|Cargo\.lock|packages\.lock\.json)"
    }
    return dict(source="local", head=head, shallow=git("rev-parse", "--is-shallow-repository").strip()=="true",
                limit=limit, more_first_parent_history_visible=len(rows)>limit,
                first_parent=[dict(sha=h, authored=a, committed=c) for h,a,c in
                              (row.split() for row in rows[:limit])],
                tracked_name_matches={k:sum(bool(re.fullmatch(p,f,re.I)) for f in files)
                                      for k,p in patterns.items()},
                limits="Tracked names only. Settings, PR membership, reviews and enforcement unknown.")


def gh(endpoint):
    data = subprocess.check_output(["gh", "api", "--hostname", "github.com", "--method", "GET", endpoint],
                                   stderr=subprocess.DEVNULL, timeout=30)
    return json.loads(data)


def pull(p, fetch):
    """Report events and their scope. Never interpret them as effective approvals."""
    head = p["head"]["sha"]
    number = p["number"]
    merged = p.get("merged_at")
    author = (p.get("user") or {}).get("id")
    out = {k:p.get(k) for k in ("number","state","draft","created_at","merged_at","closed_at",
                                "changed_files","additions","deletions","commits","merge_commit_sha")}
    out.update(head=head, base=p["base"]["ref"], has_description=bool((p.get("body") or "").strip()))
    commits = fetch(f"pulls/{number}/commits", page=True)
    if commits is not None:
        out["commit_sample"] = dict(count=len(commits), matches_total=len(commits)==p.get("commits"),
            author_times=timing([x["commit"]["author"]["date"] for x in commits]),
            committer_times=timing([x["commit"]["committer"]["date"] for x in commits]))
    files = fetch(f"pulls/{number}/files", page=True)
    if files is not None:
        out["file_sample"] = dict(count=len(files), matches_total=len(files)==p.get("changed_files"),
            test_like_names=sum(bool(re.search(r"(^|[./_-])(tests?|specs?|__tests__)([./_-]|$)",f["filename"],re.I)) for f in files))
    reviews = fetch(f"pulls/{number}/reviews", page=True)
    if reviews is not None:
        events, people = [], {}
        for r in reviews:
            user = r.get("user") or {}
            uid, when = user.get("id"), r.get("submitted_at")
            key = people.setdefault(uid,len(people)+1) if uid else None
            events.append(dict(id=r["id"], account=key, account_type=user.get("type"),
                same_as_author=author==uid if author and uid else None,
                state=r["state"], submitted_at=when, commit=r.get("commit_id"),
                on_observed_head=(head==r["commit_id"]) if r.get("commit_id") else None,
                before_merge=instant(when)<instant(merged) if merged and when else None))
        out["review_events"]=events
    checks = fetch(f"commits/{head}/check-runs", page=True)
    if checks is not None:
        out["check_total"]=checks["total_count"]
        out["checks"]=[dict(id=c["id"], head=c["head_sha"], status=c["status"],
                           conclusion=c["conclusion"], completed_at=c.get("completed_at"),
                           before_merge=instant(c["completed_at"])<instant(merged)
                           if c.get("completed_at") and merged else None)
                       for c in checks["check_runs"]]
    return out


def github(repo, prs, issues, read=gh):
    if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+",repo) or repo.split("/")[1] in {".",".."}:
        raise ValueError("Supply OWNER/REPO")
    if len(prs)+len(issues)>20 or any(i<1 for i in prs+issues):
        raise ValueError("Select at most 20 positive PR and issue numbers in total")
    coverage={}
    def fetch(route, page=False, query=""):
        endpoint = f"repos/{repo}/{route}" if route else f"repos/{repo}"
        if page:
            endpoint += "?per_page=100"+query
        try:
            result = read(endpoint)
            if not isinstance(result,(list,dict)):
                raise ValueError("Unexpected response")
        except (subprocess.SubprocessError,ValueError,OSError):
            coverage[route or "repository"]="unavailable"
            return None
        total = len(result) if isinstance(result,list) else len(result.get("check_runs",[]))
        coverage[route or "repository"]="possibly_partial" if page and total>=100 else "returned"
        return result
    result=dict(source="github", repository=repo, selected_prs=prs, selected_issues=issues,
                coverage=coverage, pulls=[], issues=[], limits="Selected sample, first page only. Current settings and returned events. No historical enforcement or deployment inference.")
    project=fetch("")
    if project is None:
        raise ValueError("Repository metadata unavailable. Check your selection and authorised gh access.")
    branch=project["default_branch"]
    if branch in {".",".."}:
        raise ValueError("Invalid branch")
    result["default_branch"]=branch
    route="branches/"+quote(branch,safe="")
    rules=fetch("rules/branches/"+quote(branch,safe=""),True)
    if rules is not None:
        result["active_rule_types"]=[r["type"] for r in rules]
    protection=fetch(route+"/protection")
    if protection is not None:
        review=protection.get("required_pull_request_reviews") or {}
        result["classic_protection"]=dict(required_reviews=review.get("required_approving_review_count"),
            dismiss_stale=review.get("dismiss_stale_reviews"), owners=review.get("require_code_owner_reviews"),
            last_push_approval=review.get("require_last_push_approval"),
            required_status_checks=protection.get("required_status_checks") is not None)
    releases=fetch("releases",True)
    if releases is not None:
        result["releases"]=[{k:r.get(k) for k in ("tag_name","published_at","prerelease")}
                            for r in releases if r.get("published_at") and not r.get("draft")]
    notices=fetch("security-advisories",True,"&state=published")
    if notices is not None:
        result["published_advisories"]=[dict(id=a["ghsa_id"],published_at=a.get("published_at"),
            withdrawn_at=a.get("withdrawn_at"), patches=[dict(package=(v.get("package") or {}).get("name"),
                affected=v.get("vulnerable_version_range"),fixed=v.get("patched_versions"))
                for v in a.get("vulnerabilities") or []]) for a in notices if a.get("state")=="published"]
    for n in prs:
        p=fetch(f"pulls/{n}")
        if p is not None:
            result["pulls"].append(pull(p,fetch))
    for n in issues:
        item=fetch(f"issues/{n}")
        if item is None:
            continue
        if "pull_request" in item:
            coverage[f"issues/{n}"]="pull_request_excluded"
            continue
        row={k:item.get(k) for k in ("number","state","state_reason","created_at","closed_at")}
        events=fetch(f"issues/{n}/timeline",True)
        if events is not None:
            row["events"]=[dict(event=e["event"], at=e.get("created_at"),commit=e.get("commit_id"),
                mentioned_pr=linked.get("number") if linked.get("pull_request") and
                linked.get("repository_url","").lower()=="https://api.github.com/repos/"+repo.lower() else None)
                for e in events if e.get("event") in {"closed","reopened","cross-referenced","marked_as_duplicate","unmarked_as_duplicate"}
                for linked in [((e.get("source") or {}).get("issue") or {})]]
        result["issues"].append(row)
    return result


def compare(before, after):
    if any(x.get("format")!="otaps-history-0.5" for x in (before,after)):
        raise ValueError("Use otaps-history-0.5 snapshots")
    if before["source"] not in ("github","synthetic") or before["source"]!=after["source"] or before["repository"].lower()!=after["repository"].lower():
        raise ValueError("Compare two GitHub snapshots of the same project or two matching fictional snapshots")
    if instant(before["collected_at"])>=instant(after["collected_at"]):
        raise ValueError("Supply the earlier snapshot first")
    result=dict(repository=before["repository"],source=before["source"],start=before["collected_at"],
                end=after["collected_at"], warning="Changes to returned records only. Check gaps in coverage and sample overlap.")
    for group, selection in [("pulls","selected_prs"),("issues","selected_issues")]:
        old,new=({r["number"]:r for r in s[group]} for s in (before,after))
        a,b=set(before[selection]),set(after[selection])
        result[group]=dict(selected_before=len(a),selected_after=len(b),
            only_before=sorted(a-b), only_after=sorted(b-a), both_visible=sorted(old.keys() & new.keys()),
            missing_before=sorted(a-old.keys()),missing_after=sorted(b-new.keys()),
            changed_fields={str(i):sorted(k for k in old[i].keys()|new[i].keys()
                                      if old[i].get(k)!=new[i].get(k))
                            for i in sorted(old.keys() & new.keys()) if old[i]!=new[i]})
    result["coverage"]=[s["coverage"] for s in (before,after)]
    result["changed_project_fields"]=[key for key in ("default_branch","active_rule_types","classic_protection",
        "releases","published_advisories") if before.get(key)!=after.get(key)]
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    modes=parser.add_subparsers(dest="mode",required=True)
    loc=modes.add_parser("local")
    loc.add_argument("path")
    loc.add_argument("--limit", type=int,default=30)
    remote=modes.add_parser("github")
    remote.add_argument("repo")
    for flag in ("pr","issue"):
        remote.add_argument("--"+flag,type=int,action="append",default=[])
    diff=modes.add_parser("compare")
    diff.add_argument("before",type=Path)
    diff.add_argument("after",type=Path)
    args=parser.parse_args()
    try:
        if args.mode=="compare":
            print(json.dumps(compare(*(json.loads(p.read_text(encoding="utf-8-sig"))
                                       for p in [args.before,args.after])),indent=2))
            return
        if args.mode=="local":
            if not 1<=args.limit<=500:
                parser.error("Choose a limit of 1 to 500")
            data=local(args.path,args.limit)
        else:
            data=github(args.repo,list(dict.fromkeys(args.pr)),list(dict.fromkeys(args.issue)))
    except (ValueError,KeyError,TypeError,OSError,subprocess.SubprocessError) as exc:
        parser.error(str(exc) if isinstance(exc,ValueError) else "Collection failed. Check input, tools and response format.")
    data.update(format="otaps-history-0.5",collected_at=datetime.now(timezone.utc).isoformat())
    print(json.dumps(data,indent=2,ensure_ascii=True))


if __name__=="__main__":
    main()
