"""Offline tests and the reproducible fictional example. No API requests."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from validate import validate
from jsonschema import ValidationError
from history import github, local, timing, gh, compare

REPO="fictional/board-papers"
EARLY="a"*40
HEAD="b"*40


def at(minute):
    return f"2026-11-02T09:{minute:02d}:00Z"


def example():
    return {
        "":dict(default_branch="main"),
        "rules/branches/main":[dict(type="pull_request")],
        "pulls/42":dict(number=42, state="closed",draft=False,head=dict(sha=HEAD),base=dict(ref="main"),
            user=dict(id=10),body="Temporary sharing, expires at noon",created_at=at(12),merged_at=at(49),
            closed_at=at(49),merge_commit_sha="c"*40,commits=10,additions=774,deletions=28,changed_files=14),
        "pulls/42/commits":[dict(commit=dict(author=dict(date=at(n)),committer=dict(date=at(n))))
                            for n in range(0,46,5)],
        "pulls/42/files":[dict(filename=f"generated/{i}.ts") for i in range(10)]+
            [dict(filename=f) for f in ("search.ts","summary.ts","sharing.test.ts","guide.md")],
        "pulls/42/reviews":[dict(id=71,user=dict(id=11,type="User"),state="APPROVED",submitted_at=at(40),commit_id=EARLY)],
        "commits/"+HEAD+"/check-runs":dict(total_count=1,check_runs=[dict(id=93,head_sha=HEAD,
            status="completed",conclusion="success",completed_at=at(48))]),
        "issues/17":dict(number=17,state="closed",state_reason="completed",created_at="2026-10-31T17:00:00Z",closed_at=at(49)),
        "issues/17/timeline":[dict(event="cross-referenced",created_at=at(13),source=dict(issue=dict(
            number=42,pull_request={"url":"redacted"},repository_url="https://api.github.com/repos/"+REPO))),
            dict(event="closed",created_at=at(49),commit_id="c"*40)],
        "releases":[dict(tag_name="1.2.1",published_at="2026-11-03T10:00:00Z",prerelease=False)],
        "security-advisories":[dict(ghsa_id="FICTIONAL-01",state="published",published_at="2026-11-04T10:00:00Z",
            vulnerabilities=[dict(package=dict(name="board-papers"),vulnerable_version_range="<1.2.1",patched_versions="1.2.1")])]
    }


def replay(data=None,prs=None,issues=None):
    if data is None:
        data=example()
    def read(path):
        key=path.split("?")[0].removeprefix("repos/"+REPO).lstrip("/")
        if key not in data:
            raise OSError("Synthetic unavailable source")
        return data[key]
    result=github(REPO,prs or [42],issues or [17],read)
    result.update(source="synthetic", format="otaps-history-0.5",collected_at="2026-11-05T10:00:00Z")
    return result


class TestHistory(unittest.TestCase):
    def test_example(self):
        self.assertEqual(replay(),json.loads((ROOT/"reviews/history-example.json").read_text()))

    def test_history_schema(self):
        result=replay()
        validate(result,"history")
        result["pulls"][0]["effort_minutes"]=45
        with self.assertRaises(ValidationError):
            validate(result,"history")

    def test_compare(self):
        a,b=replay(),replay()
        b["collected_at"]="2026-11-09T13:00:00Z"
        b["issues"][0]["state"]="open"
        b["selected_prs"].append(3)
        diff=compare(a,b)
        self.assertEqual(diff["issues"]["changed_fields"],{"17":["state"]})
        self.assertEqual(diff["pulls"]["missing_after"],[3])
        with self.assertRaises(ValueError):
            compare(b,a)
        b["repository"]="different/repo"
        with self.assertRaises(ValueError):
            compare(a,b)

    def test_ten(self):
        row=replay()["pulls"][0]
        sample=row["commit_sample"]["committer_times"]
        self.assertEqual(sample["span_seconds"],2700)
        self.assertEqual(sample["gaps_seconds"],[300]*9)
        self.assertFalse(row["review_events"][0]["on_observed_head"])
        self.assertTrue(row["checks"][0]["before_merge"])
        self.assertEqual(row["file_sample"]["test_like_names"],1)

    def test_offsets(self):
        self.assertEqual(timing(["2026-01-01T01:01:00+01:00","2026-01-01T00:00:00Z"])["span_seconds"],60)
        self.assertIsNone(timing([None,at(1)])["span_seconds"])

    def test_missing_and_partial(self):
        d=example()
        d["pulls/42/commits"]*=10
        del d["pulls/42/reviews"]
        r=replay(d)
        self.assertEqual(r["coverage"]["pulls/42/commits"],"possibly_partial")
        self.assertNotIn("review_events",r["pulls"][0])
        self.assertNotIn("classic_protection",r)
        self.assertFalse(r["pulls"][0]["commit_sample"]["matches_total"])

    def test_timing_and_identity(self):
        d=example()
        d["pulls/42/reviews"]+=[dict(id=72,user=dict(id=10,type="User"),state="DISMISSED",
            submitted_at=at(50), commit_id=HEAD),dict(id=73,user=dict(id=12,type="Bot"),state="APPROVED")]
        d["commits/"+HEAD+"/check-runs"]["check_runs"][0]["completed_at"]=at(53)
        row=replay(d)["pulls"][0]
        self.assertTrue(row["review_events"][1]["same_as_author"])
        self.assertFalse(row["review_events"][1]["before_merge"])
        self.assertIsNone(row["review_events"][2]["on_observed_head"])
        self.assertFalse(row["checks"][0]["before_merge"])

    def test_issue_and_public_scope(self):
        d=example()
        d["security-advisories"].append(dict(state="draft",ghsa_id="sensitive"))
        d["issues/18"]=dict(pull_request={})
        d["issues/17/timeline"].append(dict(event="reopened",created_at=at(50)))
        r=replay(d,issues=[17,18])
        self.assertEqual(len(r["issues"]),1)
        self.assertEqual(r["issues"][0]["events"][-1]["event"],"reopened")
        for field in ("sensitive","Temporary sharing","search.ts"):
            self.assertNotIn(field,json.dumps(r))

    def test_bounds(self):
        for name in ("../x","org/..","org/name?x","org/name/path","--help"):
            with self.assertRaises(ValueError):
                github(name,[],[],lambda _:self.fail())
        with self.assertRaises(ValueError):
            github(REPO,[1]*21,[],lambda _:self.fail())

    @patch("history.subprocess.check_output",return_value=b"{}")
    def test_get_only(self,proc):
        gh("repos/"+REPO)
        self.assertEqual(proc.call_args.args[0],["gh","api","--hostname","github.com","--method","GET","repos/"+REPO])

    def test_local_git(self):
        with TemporaryDirectory() as name:
            root=Path(name)
            def git(*args):
                subprocess.run(["git","-c","user.name=Test","-c","user.email=fake@example.invalid",
                                "-c","commit.gpgSign=false",*args],cwd=root,check=True,capture_output=True)
            git("init")
            (root/"README.md").write_text("first")
            git("add",".")
            git("commit","-m","do not export")
            git("commit","--allow-empty","-m","second")
            (root/"SECURITY.md").write_text("untracked")
            out=local(root,1)
            validate(dict(out,format="otaps-history-0.5",collected_at=at(15)),"history")
            self.assertEqual(out["tracked_name_matches"]["readme"],1)
            self.assertEqual(out["tracked_name_matches"]["security_policy"],0)
            self.assertTrue(out["more_first_parent_history_visible"])
            self.assertNotIn("fake@",json.dumps(out))
            self.assertNotIn("second",json.dumps(out))
