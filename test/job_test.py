#!/usr/bin/env python3
"""python3 test/job_test.py: bin/job against a bare repo in a temp folder. No network."""
import json, os, pathlib, re, subprocess, tempfile, unittest

JOB = pathlib.Path(__file__).resolve().parent.parent / "bin/job"
BRIEF = """Asked: 2030-01-01 10:00, "make it blue"
Job: j1
Branch: work/{id}
Title: Make {id} blue
Reviews: {reviews}
Checks: full, smoke
Lands: {lands}

# Brief {id} · P1
"""
FLEET = """- Modules: starter land-fast phone
- Repo: a/b · shared branch: `main` · x
- Must-never-break paths: `core/{a,b}.py`, `db/`
- Fix rounds: 2
"""
STATE = """# State
Updated: never
Newest head: x
Tested head: y

## Jobs
Written by the script.

| Job | What | Step | Since |
|---|---|---|---|

## Priorities
1. first

## Landed recently
-
"""


class T(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = pathlib.Path(self.tmp.name)
        self.env = {**os.environ, "HOME": str(self.d), "GIT_CONFIG_NOSYSTEM": "1", "FLEET_CHAT": "coordinator-j1"}
        self.env.pop("FLEET_STATE_BRANCH", None)
        self.sh("git init -q --bare o.git && git init -q -b main a && cd a && git config user.name t && git config user.email t@t"
                " && git remote add origin ../o.git && echo 1 > f && git add f && git commit -qm 0 && git push -q origin main"
                " && git checkout -q --orphan fleet-state && git rm -rqf . && git commit -q --allow-empty -m s && git push -q origin fleet-state")
        self.sh("git worktree add -q ../s fleet-state 2>/dev/null || (git checkout -q main && git worktree add -q ../s fleet-state)", "a")
        self.put({"fleet.md": FLEET, "STATE.md": STATE, "results.md": "# Results\n",
                  "briefs/j1/job.md": "# Job j1: Blue things\nCoordinator: C1\nNext: wait\n\n## Log\n"})

    def tearDown(self):
        self.tmp.cleanup()

    def sh(self, cmd, cwd="."):
        r = subprocess.run(["bash", "-ec", cmd], cwd=self.d / cwd, env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, cmd + r.stderr)
        return r.stdout.strip()

    def job(self, *args, cwd="a", **env):
        r = subprocess.run([str(JOB), *args], cwd=self.d / cwd, env={**self.env, **env}, capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def put(self, files):
        self.sh("git fetch -q origin && git reset -q --hard origin/fleet-state", "s")
        for f, t in files.items():
            p = self.d / "s" / f
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(t)
        self.sh("git add -A && git commit -qm put && git push -q origin HEAD:fleet-state", "s")

    def state(self, f):
        self.sh("git fetch -q origin", "s")
        return self.sh(f"git show origin/fleet-state:{f}", "s")

    def build(self, id, cmd, start=""):
        """Work on the branch, then its landing commit: a merge of it into the shared branch."""
        return self.sh(f"git fetch -q origin && git checkout -q -B work/{id} {start} && {cmd} && git add -A && git commit -q --allow-empty -m {id}"
                       f" && git checkout -q --detach origin/main && git merge -q --no-ff --no-edit work/{id} && git checkout -q -B work/{id}"
                       f" && git push -q origin work/{id} && git rev-parse HEAD", "a")

    def change(self, id, reviews="Opus high", lands="after its reviews", file=None):
        """A brief built, ready, checked, and with a LAND from every review: everything a yes needs."""
        file = file or id
        head = self.build(id, f"mkdir -p $(dirname {file}) && echo {id} > {file}", "origin/main")
        self.put({f"briefs/{id}/brief.md": BRIEF.format(id=id, reviews=reviews, lands=lands)})
        self.put({f"briefs/{id}/result.md": f"READY {head}\nBuilder: B-{id}\n"})
        self.checks(head)
        n = reviews.count("+") + 1
        self.put({f"briefs/{id}/review-1{chr(97 + i) if n > 1 else ''}.md": f"LAND {head}\n" for i in range(n)})
        return head

    def again(self, id, cmd="echo 2 >> t1"):
        """The next landing commit, checked and called ready."""
        head = self.build(id, cmd)
        self.checks(head)
        self.put({f"briefs/{id}/result.md": f"READY {head}\nBuilder: B-{id}\n"})
        return head

    def checks(self, sha, kind="PASS", names=("full", "smoke")):
        self.put({f"gates/{sha}/{c}.md": f"{kind} {sha}\nran\n" for c in names})

    def says_no(self, want, *args, **env):
        code, out = self.job("land-check", *(args or ["work/t1"]), **env)
        self.assertEqual(code, 1, out)
        self.assertIn(want, out)
        self.assertNotIn("yes", out)

    # ---- land-check
    def test_yes(self):
        head = self.change("t1", "Opus + Fable")
        self.assertEqual(self.job("land-check", "work/t1"), (0, f"yes {head}\n"))
        # Also from a detached worktree of the state branch.
        self.sh("git worktree add -q --detach ../wt origin/fleet-state", "a")
        self.assertEqual(self.job("land-check", "work/t1", cwd="wt"), (0, f"yes {head}\n"))

    def test_missing(self):
        head = self.change("t1", "Opus + Fable")
        self.sh("git rm -q briefs/t1/review-1b.md && git commit -qm x && git push -q origin HEAD:fleet-state", "s")
        self.says_no("t1/review-1b.md: missing")
        self.put({"briefs/t1/review-1b.md": f"LAND {head}\n"})
        self.sh(f"git rm -q gates/{head}/smoke.md && git commit -qm x && git push -q origin HEAD:fleet-state", "s")
        self.says_no("check smoke: no result")
        self.checks(head, "FAIL")
        self.says_no("check full: FAIL")
        self.checks(head)
        self.sh("git rm -q briefs/t1/result.md && git commit -qm x && git push -q origin HEAD:fleet-state", "s")
        self.says_no("t1/result.md: missing")
        self.says_no("no branch", "work/none")

    def test_accepted_red(self):
        head = self.change("t1")
        self.checks(head, "FAIL", ["smoke"])
        self.put({f"gates/{head}/smoke-accepted.md": "accepted, I think\n"})
        self.says_no("check smoke: FAIL")
        self.put({f"gates/{head}/smoke-accepted.md": f"ACCEPTED {head}\nthe base has it too\n"})
        self.assertEqual(self.job("land-check", "work/t1")[0], 0)

    def test_old_commit(self):
        old = self.change("t1", "Opus + Fable")
        new = self.again("t1")
        self.put({"briefs/t1/review-1a.md": f"LAND {new}\n"})
        self.says_no(f"review-1b.md: LAND is for {old[:9]}, not {new[:9]}")

    def test_same_tree(self):
        self.change("t1")
        new = self.sh("git commit -q --amend -m other && git push -q -f origin work/t1 && git rev-parse HEAD", "a")
        self.assertEqual(self.job("land-check", "work/t1"), (0, f"yes {new}\n"))

    def test_fix_among_lands(self):
        head = self.change("t1", "Opus + Fable")
        self.put({"briefs/t1/review-1b.md": f"FIX {head}\n"})
        self.says_no("review-1b.md: FIX")
        # A new round that says LAND on the very commit that was sent back.
        self.put({"briefs/t1/review-2a.md": f"LAND {head}\n", "briefs/t1/review-2b.md": f"LAND {head}\n"})
        self.says_no("review-1b.md: FIX on this very commit")

    def test_malformed(self):
        head = self.change("t1")
        for l in ("", "# Review 1", f"**LAND** {head}", f"LAND {head[:9]}", f"LAND {head}, but one thing", f"land {head}", f"LAND\n{head}",
                  f"Verdict so far: LAND {head}"):
            self.put({"briefs/t1/review-1.md": l + "\n"})
            self.says_no("t1/review-1.md: first line unreadable")
        self.put({"briefs/t1/review-1.md": f"LAND {head}\r\n"})
        self.assertEqual(self.job("land-check", "work/t1")[0], 0)
        self.put({"landing.lock": "me\n"})
        self.says_no("landing.lock is unreadable")
        self.put({"landing.lock": "free\n", "briefs/t1/brief.md": BRIEF.format(id="t1", reviews="none", lands="")})
        self.says_no("names no reviews")

    def test_words_changed(self):
        self.change("t1")
        self.put({"briefs/t1/brief.md": BRIEF.format(id="t1", reviews="Opus high", lands="after its reviews") + "Asked: green after all\n"})
        self.says_no("t1/brief.md changed after result.md")
        # Another edit of result.md doesn't cover it up; the line that says it was read does.
        old = self.state("briefs/t1/result.md") + "\n"
        self.put({"briefs/t1/result.md": old + "Reviewers: R1\n"})
        self.says_no("t1/brief.md changed after result.md")
        self.put({"briefs/t1/result.md": old + "Reviewers: R1\nTerms read: 2030-01-01 11:00\n"})
        self.assertEqual(self.job("land-check", "work/t1")[0], 0)

    def test_at_once(self):
        head = self.change("t1", "Opus + Fable", "at once")
        self.put({"briefs/t1/review-1a.md": f"READING {head}\n"})
        code, out = self.job("land-check", "work/t1")
        self.assertEqual((code, out.splitlines()[-1]), (0, f"yes {head}"))
        self.assertIn("review-1a.md", out)
        self.put({"briefs/t1/review-1a.md": f"OUT {head}\n"})
        self.says_no("review-1a.md: OUT")

    def test_shared_moved(self):
        self.change("t1")
        self.sh("git checkout -q main && echo x > g && git add g && git commit -qm g && git push -q origin main", "a")
        self.says_no("the shared branch has moved")

    def test_wrong_way_round(self):
        self.change("t1")
        self.sh("git checkout -q main && echo x > g && git add g && git commit -qm g && git push -q origin main"
                " && git checkout -q work/t1 && git merge -q --no-edit main && git push -q origin work/t1", "a")
        self.says_no("wrong way round")

    def test_stack(self):
        self.change("t1")
        self.change("t2")
        top = self.sh("git checkout -q --detach origin/main && git merge -q --no-ff --no-edit work/t1 && git merge -q --no-ff --no-edit work/t2"
                      " && git rev-parse HEAD", "a")
        stack = [top, "work/t1", "work/t2"]
        self.says_no("check full: no result", *stack)
        self.checks(top)
        self.assertEqual(self.job("land-check", *stack), (0, f"yes {top}\n"))
        self.put({"briefs/j1/job.md": "# Job j1: Blue things\nCoordinator: C1\nLanding checks: slow\n\n## Log\n"})
        self.says_no("check slow: no result", *stack)
        self.says_no("check slow: no result", "work/t1")
        self.checks(top, names=["slow"])
        self.assertEqual(self.job("land-check", *stack), (0, f"yes {top}\n"))
        self.says_no("isn't a merge of one of the branches named", top, "work/t1")
        # Something slipped into a merge that neither side has.
        bad = self.sh("echo sly > h && git add h && git commit -q --amend --no-edit && git rev-parse HEAD", "a")
        self.checks(bad, names=["full", "smoke", "slow"])
        self.says_no("isn't the plain merge", bad, "work/t1", "work/t2")

    def test_no_network(self):
        self.change("t1")
        self.sh("git remote set-url origin ../gone.git", "a")
        code, out = self.job("land-check", "work/t1")
        self.assertEqual(code, 2, out)
        self.assertNotIn("yes", out)

    # ---- what the reviewers saw
    def test_fix_on_top_of_the_landing_commit(self):
        self.change("t1")
        fix = self.sh("echo small >> t1 && git commit -qam fix && git push -q origin work/t1 && git rev-parse HEAD", "a")
        self.checks(fix)
        self.put({"briefs/t1/result.md": f"READY {fix}\n", "briefs/t1/review-1.md": f"LAND {fix}\n"})
        self.says_no("isn't a landing commit")
        # Made again, the files are the same, but that reviewer still saw only the fix.
        new = self.build("t1", "true")
        self.assertEqual(self.sh(f"git rev-parse {fix}^{{tree}}", "a"), self.sh(f"git rev-parse {new}^{{tree}}", "a"))
        self.checks(new)
        self.put({"briefs/t1/result.md": f"READY {new}\n"})
        self.says_no("its reviewer saw only a part")
        self.put({"briefs/t1/review-1.md": f"LAND {new}\n", "briefs/t1/result.md": f"READY {new}\n\n"})
        self.assertEqual(self.job("land-check", "work/t1"), (0, f"yes {new}\n"))

    def test_fix_on_top_in_a_stack(self):
        self.change("t1")
        self.change("t2")
        fix = self.sh("echo small >> t2 && git commit -qam fix && git push -q origin work/t2 && git rev-parse HEAD", "a")
        self.put({"briefs/t2/result.md": f"READY {fix}\n", "briefs/t2/review-1.md": f"LAND {fix}\n"})
        top = self.sh("git checkout -q --detach origin/main && git merge -q --no-ff --no-edit work/t1 && git merge -q --no-ff --no-edit work/t2"
                      " && git rev-parse HEAD", "a")
        self.checks(top)
        self.says_no(f"work/t2 @ {fix[:9]} isn't a landing commit", top, "work/t1", "work/t2")

    def test_shared_merged_into_the_branch(self):
        # Two parents too, but the first is the work itself: the diff against it shows the others' changes only.
        self.change("t1")
        self.sh("git checkout -q main && echo x > g && git add g && git commit -qm g && git push -q origin main"
                " && git checkout -q work/t1 && git merge -q --no-edit main && git push -q origin work/t1", "a")
        head = self.sh("git rev-parse work/t1", "a")
        self.put({"briefs/t1/result.md": f"READY {head}\n", "briefs/t1/review-1.md": f"LAND {head}\n"})
        top = self.sh("git checkout -q --detach origin/main && git merge -q --no-ff --no-edit work/t1 && git rev-parse HEAD", "a")
        self.checks(top)
        self.says_no("isn't a landing commit", top, "work/t1")

    def test_check_first(self):
        # Without land-fast reviewers read the branch against its base: an ordinary commit is fine, and nothing lands at once.
        self.put({"fleet.md": FLEET.replace(" land-fast", "")})
        self.change("t1")
        head = self.sh("echo 2 >> t1 && git commit -qam 2 && git push -q origin work/t1 && git rev-parse HEAD", "a")
        self.checks(head)
        self.put({"briefs/t1/result.md": f"READY {head}\n", "briefs/t1/review-1.md": f"LAND {head}\n"})
        self.assertEqual(self.job("land-check", "work/t1"), (0, f"yes {head}\n"))
        self.put({"briefs/t1/brief.md": BRIEF.format(id="t1", reviews="Opus", lands="at once"), "briefs/t1/result.md": f"READY {head}\nTerms read: 1\n"})
        self.says_no("doesn't land at once")

    # ---- two reviews where it must never break
    def test_must_never_break(self):
        for id, file in (("t1", "core/b.py"), ("t2", "db/x/y.sql")):
            self.change(id, file=file)
            self.says_no(f"touches {file}, which must never break: 2 reviews, and its brief names 1", f"work/{id}")
        self.change("t3", "Opus + Fable", file="core/a.py")
        self.assertEqual(self.job("land-check", "work/t3")[0], 0)
        self.change("t4", file="core/c.py")
        self.assertEqual(self.job("land-check", "work/t4")[0], 0)
        self.put({"fleet.md": FLEET + "- Reviews of a must-never-break change: 1\n"})
        self.assertEqual(self.job("land-check", "work/t1")[0], 0)
        for l in ("", "- Must-never-break paths: <paths | none>\n", "- Must-never-break paths: core\n"):
            self.put({"fleet.md": FLEET.replace("- Must-never-break paths: `core/{a,b}.py`, `db/`\n", l)})
            self.says_no("Must-never-break paths", "work/t4")
        self.put({"fleet.md": FLEET.replace("`core/{a,b}.py`, `db/`", "none")})
        self.assertEqual(self.job("land-check", "work/t1")[0], 0)

    def test_moved_away(self):
        self.sh("git checkout -q main && mkdir core && seq 50 > core/a.py && git add -A && git commit -qm a && git push -q origin main", "a")
        self.change("t1")
        self.assertEqual(self.job("land-check", "work/t1")[0], 0)
        head = self.again("t1", "git mv core/a.py other.py")
        self.put({"briefs/t1/review-2.md": f"LAND {head}\n"})
        self.says_no("touches core/a.py")

    def test_reviewers_line(self):
        self.change("t1")
        for l in ("Fable xhigh, Opus xhigh", "Fable xhigh and Opus xhigh", "Fable xhigh & Opus xhigh", "Fable xhigh / Opus xhigh", "Opus xhigh | Fable xhigh",
                  "Fable xhigh Opus xhigh", "Opus xhigh +", "<model and effort> + <model and effort>", "two Opus xhigh", "Opus xhigh (small)"):
            self.put({"briefs/t1/brief.md": BRIEF.format(id="t1", reviews=l, lands="after its reviews")})
            self.says_no("Reviews: " + l)

    def test_lands_line(self):
        self.change("t1")
        for l in ("at once | after its reviews", "after its reviews | at once", "at once, please", "", "soon"):
            self.put({"briefs/t1/brief.md": BRIEF.format(id="t1", reviews="Opus", lands=l)})
            self.says_no('"Lands:"')

    # ---- rounds
    def test_at_once_in_a_fix_round(self):
        head = self.change("t1", "Opus + Fable", "at once")
        self.put({"briefs/t1/review-1a.md": f"FIX {head}\n"})
        self.says_no("review-1a.md: FIX")
        new = self.again("t1")
        code, out = self.job("land-check", "work/t1")
        self.assertEqual((code, out.splitlines()[-1]), (0, f"yes {new}"), out)
        self.assertIn("t1/review-2a.md, t1/review-2b.md", out)
        self.assertIn("round 2: missing, missing", self.job("status", "j1")[1])
        # Read on another commit than the one that would land.
        self.put({"briefs/t1/review-2a.md": f"READING {head}\n"})
        self.says_no(f"review-2a.md: READING is for {head[:9]}")

    def test_old_round_still_read(self):
        head = self.change("t1", "Opus + Fable")
        self.put({"briefs/t1/review-1b.md": f"READING {head}\n"})
        new = self.again("t1")
        self.put({f"briefs/t1/review-2{x}.md": f"LAND {new}\n" for x in "ab"})
        self.says_no("t1/review-1b.md: READING, and round 2 was started")
        self.assertEqual(self.job("last", "briefs/t1")[1], "not the last: end your turn.\n")
        self.assertIn("waiting for t1/review-1b.md", self.job("status", "j1")[1])
        self.put({"briefs/t1/review-1b.md": f"FIX {head}\n"})
        self.says_no("t1/review-1b.md: FIX came after READY")
        out = self.job("last", "briefs/t1")[1]
        self.assertIn("message the builder, B-t1", out)
        self.assertIn("review-1b.md FIX", out)
        self.assertIn("waiting for t1/review-1b.md", self.job("status", "j1")[1])
        # Answered: a new commit, and a round that read it.
        third = self.again("t1", "echo 3 >> t1")
        self.put({f"briefs/t1/review-3{x}.md": f"LAND {third}\n" for x in "ab"})
        self.assertEqual(self.job("land-check", "work/t1"), (0, f"yes {third}\n"))

    def test_old_round_never_read(self):
        self.change("t1", "Opus + Fable")
        self.sh("git rm -q briefs/t1/review-1b.md && git commit -qm x && git push -q origin HEAD:fleet-state", "s")
        new = self.again("t1")
        self.put({f"briefs/t1/review-2{x}.md": f"LAND {new}\n" for x in "ab"})
        self.says_no("t1/review-1b.md: missing, and round 2 was started")

    def test_wrong_commit_is_no_new_round(self):
        # A reviewer that names another commit than READY: told, not waited for.
        self.change("t1")
        self.put({"briefs/t1/review-1.md": f"LAND {'b' * 40}\n"})
        self.says_no("review-1.md: LAND is for bbbbbbbbb")
        self.assertIn("message the coordinator", self.job("last", "briefs/t1")[1])

    def test_odd_name(self):
        head = self.change("t1")
        self.put({"briefs/t1/review-1-b.md": f"FIX {head}\n"})
        self.says_no("t1/review-1-b.md: a name that says no round")
        self.assertIn("waiting for t1/review-1-b.md", self.job("status", "j1")[1])

    def test_one_review_becomes_two(self):
        head = self.change("t1", file="core/a.py")
        self.put({"briefs/t1/brief.md": BRIEF.format(id="t1", reviews="Opus + Fable", lands="after its reviews"),
                  "briefs/t1/result.md": f"READY {head}\nTerms read: 1\n"})
        self.says_no("t1/review-1b.md: missing")
        self.put({"briefs/t1/review-1b.md": f"LAND {head}\n"})
        self.assertEqual(self.job("land-check", "work/t1")[0], 0)

    def test_two_reviews_become_one(self):
        head = self.change("t1", "Opus + Fable")
        self.put({"briefs/t1/brief.md": BRIEF.format(id="t1", reviews="Opus", lands="after its reviews"),
                  "briefs/t1/result.md": f"READY {head}\nBuilder: B-t1\nTerms read: 1\n"})
        self.assertEqual(self.job("land-check", "work/t1"), (0, f"yes {head}\n"))
        self.put({"briefs/t1/review-1b.md": f"FIX {head}\n"})
        self.says_no("review-1b.md: FIX")

    # ---- a shallow clone: a cloud chat's session hook fetches 50 commits
    def busy(self, n):
        """n more commits on the state branch."""
        old = self.state("STATE.md") and self.sh("git rev-parse origin/fleet-state", "s")
        text = "".join(f"commit refs/heads/fleet-state\ncommitter t <t@t> {1900000000 + i} +0000\ndata 1\nx\n" + (f"from {old}\n" if not i else "") + "\n" for i in range(n))
        (self.d / "many").write_text(text)
        self.sh("git fast-import --quiet < ../many", "o.git")

    def shallow(self):
        self.sh(f"rm -rf c && git clone -q --depth=50 --no-single-branch file://{self.d}/o.git c && test -f c/.git/shallow")

    def test_shallow(self):
        head = self.change("t1")
        self.put({"briefs/t1/review-1.md": f"FIX {head}\n"})
        new = self.again("t1")
        self.put({"briefs/t1/review-2.md": f"LAND {new}\n"})
        self.busy(100)
        self.shallow()
        self.assertIn("message the coordinator, C1", self.job("last", "briefs/t1", cwd="c")[1])
        self.shallow()
        self.assertEqual(self.job("land-check", "work/t1", cwd="c"), (0, f"yes {new}\n"))

    def test_too_shallow(self):
        head = self.change("t1")
        self.put({"briefs/t1/review-1.md": f"FIX {head}\n"})
        new = self.again("t1")
        self.put({"briefs/t1/review-2.md": f"LAND {new}\n"})
        self.busy(1200)
        self.shallow()
        code, out = self.job("land-check", "work/t1", cwd="c")
        self.assertEqual(code, 1, out)
        self.assertIn("too shallow", out)
        self.assertNotIn("answered it", out)
        # The next look reaches further back.
        self.assertEqual(self.job("land-check", "work/t1", cwd="c"), (0, f"yes {new}\n"))
        self.shallow()
        out = self.job("last", "briefs/t1", cwd="c")[1]
        self.assertIn("message the coordinator, C1", out)
        self.assertIn("too shallow", out)

    # ---- taken out, and not brought back
    def test_half_a_change(self):
        first = self.change("t1", lands="at once")
        self.sh("git push -q origin work/t1:main", "a")
        self.put({"briefs/t1/review-1.md": f"OUT {first}\n"})
        self.sh("git fetch -q && git checkout -q --detach origin/main && git revert --no-edit -m 1 HEAD && git push -q origin HEAD:main", "a")
        # The builder merges as usual: git leaves the old part out, and the diff shows only the fix.
        new = self.again("t1", "echo fix > t1-fix")
        self.assertEqual(self.sh(f"git ls-tree --name-only {new}", "a"), "f\nt1-fix")
        self.put({"briefs/t1/review-2.md": f"LAND {new}\n"})
        self.says_no(f"{first[:9]} was taken out, and isn't back in {new[:9]}: bring it back first")
        # As it should be: the shared branch merged in, the revert reverted.
        new = self.again("t1", "git merge -q --no-edit origin/main && git revert --no-edit $(git log --format=%H --grep='This reverts' -1) >&2")
        self.put({"briefs/t1/review-3.md": f"LAND {new}\n"})
        self.assertIn("t1\n", self.sh(f"git ls-tree --name-only {new}", "a"))
        self.assertEqual(self.job("land-check", "work/t1"), (0, f"yes {new}\n"))

    def test_half_a_change_long_ago(self):
        # The take-out lies further back than a cloud chat's clone of the code goes.
        first = self.change("t1", lands="at once")
        self.sh("git push -q origin work/t1:main", "a")
        self.put({"briefs/t1/review-1.md": f"OUT {first}\n"})
        self.sh("git fetch -q && git checkout -q --detach origin/main && git revert --no-edit -m 1 HEAD && for i in $(seq 60); do git commit -q --allow-empty -m x; done"
                " && git push -q origin HEAD:main", "a")
        new = self.again("t1", "echo fix > t1-fix")
        self.put({"briefs/t1/review-2.md": f"LAND {new}\n"})
        self.shallow()
        code, out = self.job("land-check", "work/t1", cwd="c")
        self.assertEqual(code, 1, out)
        self.assertIn("bring it back first", out)

    def test_half_a_change_in_a_stack(self):
        # The branch doesn't hold the revert itself: only on the stack's top is the old part gone.
        first = self.change("t1", lands="at once")
        self.sh("git push -q origin work/t1:main", "a")
        new = self.again("t1", "echo fix > t1-fix")
        self.put({"briefs/t1/review-1.md": f"FIX {first}\n"})
        self.put({"briefs/t1/result.md": f"BUILDING\n"})
        self.put({"briefs/t1/result.md": f"READY {new}\n"})
        self.put({"briefs/t1/review-2.md": f"LAND {new}\n"})
        self.assertEqual(self.job("land-check", "work/t1")[0], 0)
        top = self.sh("git fetch -q && git checkout -q --detach origin/main && git revert --no-edit -m 1 HEAD >&2 && git push -q origin HEAD:main"
                      " && git merge -q --no-ff --no-edit work/t1 && git rev-parse HEAD", "a")
        self.checks(top)
        self.says_no("bring it back first", top, "work/t1")

    # ---- the lock
    def test_lock(self):
        self.assertEqual(self.job("lock", "j1")[0], 0)
        self.assertEqual(self.job("lock", "j1")[0], 0)
        self.change("t1")
        self.assertEqual(self.job("land-check", "work/t1")[0], 0)
        self.says_no("the lock is coordinator-j1's", FLEET_CHAT="coordinator-j2")
        self.assertEqual(self.job("lock", "j1", FLEET_CHAT="coordinator-j2")[0], 1)
        self.assertEqual(self.job("unlock", "j1", FLEET_CHAT="coordinator-j2")[0], 1)
        code, out = self.job("lock", "j1", "--override", "me", FLEET_CHAT="coordinator-j2")
        self.assertEqual(code, 1, out)
        self.put({"landing.lock": "HELD coordinator-j1 j1 2020-01-01T00:00Z\n"})
        self.assertEqual(self.job("lock", "j1", FLEET_CHAT="coordinator-j2")[0], 1)
        self.assertEqual(self.job("lock", "j1", "--override", "the owner: it's dead", FLEET_CHAT="coordinator-j2")[0], 0)
        self.assertIn("the owner: it's dead", self.state("landing.lock"))
        self.assertEqual(self.job("unlock", "j1", FLEET_CHAT="coordinator-j2")[0], 0)
        self.assertEqual(self.state("landing.lock"), "free")

    def test_two_racers(self):
        self.sh("git clone -q o.git b")
        for _ in range(4):
            ps = [subprocess.Popen([str(JOB), "lock", "j1"], cwd=self.d / c, env={**self.env, "FLEET_CHAT": n}, stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT, text=True) for c, n in (("a", "one"), ("b", "two"))]
            out = [p.communicate()[0] for p in ps]
            codes = [p.returncode for p in ps]
            self.assertEqual(sorted(codes), [0, 1], out)
            self.assertIn(("one", "two")[codes.index(0)], self.state("landing.lock"))
            self.put({"landing.lock": "free\n"})

    # ---- writing
    def test_record(self):
        head = "a" * 40
        code, out = self.job("record", "j1", "built | t1", "--step", "in review", "--set", f"Newest head: {head}", "--result", "| j1 | x |")
        self.assertEqual(code, 0, out)
        s = self.state("STATE.md")
        self.assertRegex(s, r"\| j1 \| Blue things \| in review \| 20")
        self.assertIn(f"Newest head: {head}\nTested head: y", s)
        self.assertIn("1. first", s)
        self.assertIn("built / t1", self.state("briefs/j1/job.md"))
        self.assertIn("| j1 | x |", self.state("results.md"))
        self.job("lock", "j1")
        self.assertEqual(self.job("record", "j1", "landed", "--close", "--unlock")[0], 0)
        s = self.state("STATE.md")
        self.assertNotIn("| j1 |", s)
        self.assertIn("**j1**, Blue things: landed", s)
        self.assertEqual(self.state("landing.lock"), "free")
        code, out = self.job("record", "j1", "x", "--set", "No such: 1")
        self.assertEqual(code, 1, out)
        self.assertNotIn("- 20 x", self.state("briefs/j1/job.md"))

    def test_many_writers(self):
        self.sh("git clone -q o.git b && git clone -q o.git c")
        ps = [subprocess.Popen([str(JOB), "record", "j1", f"line {c}"], cwd=self.d / c, env=self.env, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, text=True) for c in "abc"]
        for p in ps:
            self.assertEqual((p.communicate()[0], p.returncode), ("recorded\n", 0))
        log = self.state("briefs/j1/job.md")
        for c in "abc":
            self.assertEqual(log.count(f"line {c}"), 1)

    def test_push_fails(self):
        hook = self.d / "o.git/hooks/pre-receive"
        hook.write_text("#!/bin/sh\necho x >> tries\nexit 1\n")
        hook.chmod(0o755)
        code, out = self.job("record", "j1", "x")
        self.assertEqual(code, 2, out)
        self.assertIn("NOT written, 4 tries", out)
        self.assertEqual((self.d / "o.git/tries").read_text().count("x"), 4)
        code, out = self.job("lock", "j1")
        self.assertEqual(code, 2, out)
        self.assertNotIn("yes", out)
        hook.unlink()
        self.assertNotIn("worktree", self.sh("git worktree list --porcelain | grep /tmp.*wt$ || true", "a"))

    def test_push_answer_lost(self):
        # The server takes the push, but the client only hears an error.
        real = self.sh("command -v git")
        (self.d / "bin").mkdir()
        (self.d / "bin/git").write_text(f'#!/bin/sh\nif [ "$1" = push ]; then {real} "$@"; echo "unexpected disconnect" >&2; exit 128; fi\nexec {real} "$@"\n')
        (self.d / "bin/git").chmod(0o755)
        code, out = self.job("record", "j1", "once only", PATH=f"{self.d}/bin:{self.env['PATH']}")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.state("briefs/j1/job.md").count("once only"), 1)

    def test_only_the_state_branch_moves(self):
        self.change("t1")
        refs = lambda: [l for l in self.sh("git ls-remote ../o.git", "a").splitlines() if "fleet-state" not in l]
        before = refs()
        for a in (["lock", "j1"], ["land-check", "work/t1"], ["record", "j1", "x", "--close"], ["unlock", "j1"], ["board", "s.json"]):
            self.assertEqual(self.job(*a)[0], 0, a)
        self.assertEqual(refs(), before)

    # ---- status, last, board
    def test_status(self):
        head = self.change("t1", "Opus + Fable")
        self.assertIn("j1: all in\n", self.job("status", "j1")[1])
        self.put({"briefs/t1/review-1b.md": f"READING {head}\n"})
        out = self.job("status", "j1")[1]
        self.assertIn("j1: waiting for t1/review-1b.md", out)
        self.assertRegex(out, r"quiet 0 min\nlock: free · next: wait")
        self.assertEqual(self.job("status", "nope")[0], 1)
        for k in ("FIX", "OUT"):
            self.put({"briefs/t1/review-1b.md": f"{k} {head}\n"})
            self.assertIn(f"j1: waiting for t1/review-1b.md: {k}", self.job("status", "j1")[1])

    def test_last(self):
        head = self.change("t1", "Opus + Fable")
        ask = lambda: self.job("last", "briefs/t1")[1]
        self.assertIn("the last: message the coordinator, C1, exactly this:\nround 1 of t1: review-1a.md LAND, review-1b.md LAND", ask())
        self.put({"briefs/t1/review-1a.md": f"READING {head}\n"})
        self.assertEqual(ask(), "not the last: end your turn.\n")
        self.put({"briefs/t1/review-1a.md": f"FIX {head}\n"})
        self.assertIn("message the builder, B-t1", ask())
        self.put({"briefs/t1/review-1a.md": f"OUT {head}\n"})
        self.assertIn("message the coordinator, C1", ask())
        self.put({"briefs/t1/review-1a.md": "Verdict: fine\n"})
        self.assertIn("Mend it", ask())
        self.put({"briefs/t1/review-1a.md": f"LAND {'b' * 40}\n"})
        self.assertIn("they read different commits", ask())
        self.put({"briefs/t1/review-1a.md": f"LAND {head}\n"})
        # A round that found nothing (a conflict, a new term) uses up no fix round; the third FIX does.
        for n in (2, 3, 4):
            head = self.again("t1", f"echo {n} >> t1")
            self.assertEqual(ask(), "not the last: end your turn.\n")
            self.put({f"briefs/t1/review-{n}{x}.md": f"FIX {head}\n" for x in "ab"})
            self.assertIn("message the builder" if n < 4 else "message the coordinator", ask())
            self.put({"briefs/t1/result.md": "BUILDING\nBuilder: B-t1\n"})
            self.assertNotIn("hasn't answered", self.job("status", "j1")[1])
            self.put({"briefs/t1/result.md": f"READY {head}\nBuilder: B-t1\n"})
        self.assertIn("its fix rounds are used up", ask())

    def test_last_wakes_the_coordinator_too(self):
        ask = lambda id: self.job("last", f"briefs/{id}")[1]
        for id, reviews, file in (("t1", "Opus", "t1"), ("t2", "Opus + Fable", "core/a.py"), ("t3", "Opus", "core/b.py")):
            head = self.change(id, reviews, "at once", file)
            self.put({f"briefs/{id}/{'review-1a' if '+' in reviews else 'review-1'}.md": f"FIX {head}\n"})
            self.assertNotIn("coordinator", ask(id))
            self.sh(f"git push -q origin work/{id}:main", "a")
            (self.assertNotIn if id == "t1" else self.assertIn)("and the coordinator, C1, exactly this:", ask(id))
            self.assertIn(f"message the builder, B-{id}", ask(id))
        self.assertIn("reads like an OUT", ask("t2"))
        # Its next round isn't in yet, and what the old FIX was about was answered: nobody is woken twice.
        head = self.again("t2", "echo 2 >> core/a.py")
        self.put({f"briefs/t2/review-2{x}.md": f"FIX {head}\n" for x in "ab"})
        self.assertNotIn("coordinator", ask("t2"))

    def test_last_can_always_tell_somebody(self):
        head = self.change("t1", "Opus, Fable", "at once")
        out = self.job("last", "briefs/t1")[1]
        self.assertIn("message the coordinator, C1, exactly this:", out)
        self.assertIn("review-1.md LAND", out)
        self.assertIn("can't count the reviews", out)
        self.change("t2", "Opus", "at once")
        head = self.sh("git push -q origin work/t2:main && git rev-parse work/t2", "a")
        self.put({"briefs/t2/review-1.md": f"FIX {head}\n", "fleet.md": "- Modules: land-fast\n- Repo: a/b · shared branch: `main` · x\n"})
        out = self.job("last", "briefs/t2")[1]
        self.assertIn("message the builder, B-t2", out)
        self.assertIn("and the coordinator, C1, exactly this:", out)
        self.assertIn("Must-never-break paths", out)

    def test_status_of_a_closed_job(self):
        self.assertNotIn("closed", self.job("status", "j1")[1])
        self.job("record", "j1", "go")
        out = self.job("status", "j1")[1]
        self.assertNotIn("closed", out)
        self.assertRegex(out, r"page quiet \d+ min")
        self.job("record", "j1", "in", "--close")
        self.assertIn("j1: closed", self.job("status", "j1")[1])

    def test_last_gate(self):
        sha = "c" * 40
        self.checks(sha, names=["s1"])
        self.assertIn("not the last", self.job("last", f"gates/{sha}", "j1", "s1", "s2")[1])
        self.checks(sha, "FAIL", ["s2"])
        self.assertIn("C1, exactly this:\nthe set on ccccccccc: s1 PASS, s2 FAIL", self.job("last", f"gates/{sha}", "j1", "s1", "s2")[1])

    def test_board(self):
        self.change("t1")
        self.put({"b.json": json.dumps({"rows": [{"section": "meta", "id": "asof", "title": "Jan 2, 9:05 am Central"}, {"section": "next", "id": "z"}]})})
        self.job("record", "j1", "go")
        self.assertEqual(self.job("board", "b.json", "Europe/Paris")[0], 0)
        rows = json.loads(self.state("b.json"))["rows"]
        self.assertEqual([(r["section"], r["id"]) for r in rows], [("meta", "asof"), ("next", "z"), ("progress", "t1")])
        self.assertEqual((rows[2]["title"], rows[2]["step"], rows[2]["priority"]), ("Make t1 blue", 5, "Should-do"))
        self.assertRegex(rows[0]["title"], r"^\w+ \d+, \d+:\d\d [ap]m Central$")
        self.assertNotIn("Jan 2, 9:05", rows[0]["title"])
        self.sh("git push -q origin work/t1:main", "a")
        self.job("board", "b.json")
        self.assertEqual([r["section"] for r in json.loads(self.state("b.json"))["rows"]], ["meta", "next", "done"])

    def rows(self, *args):
        code, out = self.job("board", "b.json", *args)
        self.assertEqual(code, 0, out)
        return [(r["section"], r["id"]) for r in json.loads(self.state("b.json"))["rows"]], out

    def test_board_after_the_close(self):
        head = self.change("t1", lands="at once")
        self.put({"briefs/t1/review-1.md": f"READING {head}\n"})
        self.job("record", "j1", "go")
        self.sh("git push -q origin work/t1:main", "a")
        self.assertEqual(self.rows()[0], [("progress", "t1")])
        self.put({"briefs/t1/review-1.md": f"LAND {head}\n"})
        self.job("record", "j1", "in", "--close")
        self.assertEqual(self.rows()[0], [("done", "t1")])
        # Taken off the list by hand, it stays off.
        self.put({"b.json": json.dumps({"rows": []})})
        self.assertEqual(self.rows()[0], [])

    def test_board_never_run_before_the_close(self):
        self.change("t1")
        self.sh("git push -q origin work/t1:main", "a")
        self.assertEqual(self.job("record", "j1", "in", "--close")[0], 0)
        self.assertEqual(self.rows()[0], [("done", "t1")])

    def test_board_keeps_rows_without_a_job(self):
        self.change("t1")
        self.change("t2")
        # By hand: one with no brief, two in one row, one whose brief is in no job, and one that's done.
        mine = [{"section": "progress", "id": i, "order": n, "note": "by hand"} for n, i in enumerate(("x1", "x2, x3", "x4"), 1)]
        self.put({"briefs/x4/brief.md": "Branch: work/x4\nTitle: Old form\n",
                  "b.json": json.dumps({"rows": [*mine, {"section": "progress", "id": "t1", "title": "old"}, {"section": "done", "id": "x5"}]})})
        self.job("record", "j1", "go")
        ids = ["t1", "t2", "x1", "x2, x3", "x4"]
        for _ in range(2):  # a second run changes nothing
            self.assertEqual(self.rows()[0], [("progress", i) for i in ids] + [("done", "x5")])
        rows = json.loads(self.state("b.json"))["rows"]
        self.assertEqual([r["order"] for r in rows], [1, 2, 3, 4, 5, 1])
        self.assertEqual([r.get("note") for r in rows[2:5]], ["by hand"] * 3)
        # A row the script wrote goes with its job; those by hand stay, with no job open at all too.
        self.sh("git push -q origin work/t1:main", "a")
        self.job("record", "j1", "stopped", "--close")
        self.assertEqual(self.rows()[0], [("progress", i) for i in ids[2:]] + [("done", "t1"), ("done", "x5")])

    def row(self, id, more=""):
        """Give a brief the line that puts it under another id on the status page."""
        self.put({f"briefs/{id}/brief.md": BRIEF.format(id=id, reviews="Opus high", lands="after its reviews").replace("\nReviews:", f"\nRow: X1\n{more}Reviews:")})

    def page(self, *rows):
        self.put({"b.json": json.dumps({"rows": [dict(zip(("section", "id"), r[:2]), **(r[2] if len(r) > 2 else {})) for r in rows]})})

    def found(self, id):
        return [r for r in json.loads(self.state("b.json"))["rows"] if r["id"] == id]

    def test_board_row(self):
        self.change("t1")
        self.row("t1")
        self.job("record", "j1", "go")
        self.page(("next", "z"), ("progress", "X1", {"title": "by hand", "step": 1, "note": "ask Ann", "follows": "z"}), ("progress", "x2"))
        for _ in range(2):
            self.assertEqual(self.rows()[0], [("next", "z"), ("progress", "X1"), ("progress", "x2")])
            self.assertEqual(self.found("X1"), [{"section": "progress", "id": "X1", "title": "Make t1 blue", "priority": "Should-do", "step": 5,
                                                 "note": "ask Ann", "follows": "z", "order": 1}])
        self.row("t1", "Note: from the brief\n")
        self.rows()
        self.assertEqual((self.found("X1")[0]["note"], self.found("X1")[0]["follows"]), ("from the brief", "z"))
        self.row("t1", "Note:\n")  # an empty one clears it
        self.rows()
        self.assertEqual(self.found("X1")[0]["note"], "")
        self.sh("git push -q origin work/t1:main", "a")
        self.assertEqual(self.rows()[0], [("next", "z"), ("progress", "x2"), ("done", "X1")])
        self.assertEqual(self.found("X1")[0]["follows"], "z")

    def test_board_row_after_the_close(self):
        self.change("t1")
        self.row("t1")
        self.page(("progress", "X1", {"note": "by hand"}))
        self.sh("git push -q origin work/t1:main", "a")
        self.job("record", "j1", "in", "--close")
        self.assertEqual(self.rows()[0], [("done", "X1")])
        self.assertNotIn("note", self.found("X1")[0])  # what it said was about the work under way

    def test_board_row_of_a_job_that_stopped(self):
        self.change("t1")
        self.row("t1")
        self.job("record", "j1", "go")
        self.assertEqual(self.rows()[0], [("progress", "X1")])
        self.job("record", "j1", "stopped", "--close")
        self.assertEqual(self.rows()[0], [])

    def test_board_two_briefs_one_row(self):
        self.job("record", "j1", "go")
        self.change("t1")
        self.row("t1")
        self.change("t2")
        self.row("t2")
        self.put({"briefs/t2/result.md": "BUILDING\n", "briefs/t2/review-1.md": f"READING {'a' * 40}\n", "briefs/j2/job.md": "# Job j2: More\n\n## Log\n",
                  "briefs/t2/brief.md": self.state("briefs/t2/brief.md").replace("Job: j1", "Job: j2") + "\n"})
        self.job("record", "j2", "go")
        self.assertEqual(self.rows()[0], [("progress", "X1")])
        self.assertEqual((self.found("X1")[0]["step"], self.found("X1")[0]["title"]), (2, "Make t2 blue"))
        # One is in, its job open or closed: the row waits for the other.
        self.sh("git push -q origin work/t1:main", "a")
        self.assertEqual(self.rows()[0], [("progress", "X1")])
        self.job("record", "j1", "in", "--close")
        self.assertEqual(self.rows()[0], [("progress", "X1")])
        head = self.sh("git checkout -q --detach origin/main && git merge -q --no-ff --no-edit work/t2 && git push -q origin HEAD:main && git rev-parse work/t2", "a")
        self.put({"briefs/t2/result.md": f"READY {head}\n", "briefs/t2/review-1.md": f"LAND {head}\n"})
        self.assertEqual(self.rows()[0], [("done", "X1")])

    def test_board_closed_with_half_a_row(self):
        self.change("t1")
        self.row("t1")
        self.change("t2")
        self.row("t2")
        self.sh("git push -q origin work/t1:main", "a")
        self.page(("progress", "X1", {"title": "Both", "step": 3, "note": "by hand", "follows": "z"}))
        self.job("record", "j1", "half", "--close")
        for _ in range(2):
            rows, out = self.rows()
            self.assertEqual(rows, [("progress", "X1")])
            self.assertEqual(self.found("X1"), [{"section": "progress", "id": "X1", "title": "Both", "step": 3, "note": "by hand", "follows": "z", "order": 1}])
            self.assertIn("X1: not done, not in and in no open job: t2 (given up? take its \"Row:\" line out)", out)

    def test_board_row_waits_for_a_closed_job(self):
        self.job("record", "j1", "go")
        for id in ("t1", "t2"):
            self.change(id)
            self.row(id)
        self.put({"briefs/j2/job.md": "# Job j2: More\n\n## Log\n", "briefs/t2/brief.md": self.state("briefs/t2/brief.md").replace("Job: j1", "Job: j2") + "\n"})
        self.job("record", "j2", "go")
        self.assertEqual(self.rows()[0], [("progress", "X1")])
        self.job("record", "j1", "stopped", "--close")
        self.assertEqual(self.rows()[0], [("progress", "X1")])
        self.sh("git push -q origin work/t2:main", "a")
        for close in (False, True, True):  # t2 is in, its job open, then closed
            if close:
                self.job("record", "j2", "in", "--close")
            rows, out = self.rows()
            self.assertEqual(rows, [("progress", "X1")])
            self.assertIn("X1: not done, not in and in no open job: t1", out)
        # Its jobs fall off the end of "Landed recently": still the same, and it's found once it's in.
        self.put({"STATE.md": self.state("STATE.md").split("## Landed recently")[0] + "## Landed recently\n-\n"})
        self.assertEqual(self.rows()[0], [("progress", "X1")])
        self.sh("git checkout -q --detach origin/main && git merge -q --no-ff --no-edit work/t1 && git push -q origin HEAD:main", "a")
        self.assertEqual(self.rows()[0], [("done", "X1")])

    def test_board_row_line_added_late(self):
        self.change("t1")
        self.sh("git push -q origin work/t1:main", "a")
        self.job("record", "j1", "in", "--close")
        self.assertEqual(self.rows()[0], [("done", "t1")])
        self.row("t1")
        self.assertEqual(self.rows()[0], [("done", "t1")])  # no such row yet: nothing is lost
        self.page(("progress", "X1"), ("next", "t1"), ("done", "t1"), ("done", "d"))
        for _ in range(2):
            self.assertEqual(self.rows()[0], [("done", "X1"), ("done", "d")])

    def test_board_nothing_twice(self):
        self.change("t1")
        self.change("t2")
        self.row("t2")
        self.job("record", "j1", "go")
        self.page(("meta", "asof"), ("next", "t1"), ("next", "X1"), ("next", "z"), ("next", "d"), ("done", "d"), ("done", "t2"))
        rows, out = self.rows()
        self.assertEqual(rows, [("meta", "asof"), ("next", "z"), ("progress", "t1"), ("progress", "X1"), ("done", "d")])
        self.assertIn('note: X1: taken out of "next", it\'s in "progress"', out)
        self.sh("git push -q origin work/t1:main", "a")
        self.assertEqual(self.rows()[0], [("meta", "asof"), ("next", "z"), ("progress", "X1"), ("done", "t1"), ("done", "d")])

    def test_board_takes_out_of_next_only(self):
        self.change("t1")
        self.change("t2")
        self.row("t2")
        self.job("record", "j1", "go")
        others = [(s, i) for s in ("waiting", "gate", "own") for i in ("t1", "X1", "t2")]
        self.page(*others, ("next", "t1"), ("next", "X1"), ("next", "t2"))
        self.assertEqual(self.rows()[0], [*others, ("progress", "t1"), ("progress", "X1")])
        self.sh("git push -q origin work/t1:main", "a")
        self.assertEqual(self.rows()[0], [*others, ("progress", "X1"), ("done", "t1")])

    def test_board_bad_brief(self):
        self.change("t1")
        self.change("t2")
        self.put({"briefs/t1/brief.md": "Job: j1\nBranch: work/t1\nTitle: No reviews\n"})
        self.job("record", "j1", "go")
        rows, out = self.rows()
        self.assertIn(("progress", "t2"), rows)
        self.assertIn("t1: its brief names no reviews", out)

    def test_board_taken_out(self):
        self.job("record", "j1", "go")
        self.change("t1")
        self.change("t2")
        # Landed as a stack: what's taken out is the merge above the branch.
        self.sh("git checkout -q --detach origin/main && git merge -q --no-ff --no-edit work/t1 && git merge -q --no-ff --no-edit work/t2"
                " && git push -q origin HEAD:main", "a")
        self.assertEqual(sorted(self.rows()[0]), [("done", "t1"), ("done", "t2")])
        self.sh("git revert --no-edit -m 1 HEAD^ && git push -q origin HEAD:main", "a")
        self.assertEqual(self.rows()[0], [("progress", "t1"), ("done", "t2")])
        self.assertIn("waiting for t1: taken out", self.job("status", "j1")[1])
        # The revert reverted: it's in again.
        self.sh("git revert --no-edit HEAD && git push -q origin HEAD:main", "a")
        self.assertEqual(sorted(self.rows()[0]), [("done", "t1"), ("done", "t2")])

    def release(self, id, more=""):
        """A brief that's done only when it's released."""
        self.put({f"briefs/{id}/brief.md": BRIEF.format(id=id, reviews="Opus high", lands="after its reviews").replace("\nReviews:", f"\nDone when: released\n{more}Reviews:")})

    def out(self, id):
        """Released from the shared branch as it is now."""
        return f"{id}@" + self.sh("git fetch -q origin main && git rev-parse origin/main", "a")

    def test_board_done_when_released(self):
        self.change("t1")
        self.release("t1")
        self.job("record", "j1", "go")
        self.assertEqual((self.rows()[0], self.found("t1")[0]["step"]), ([("progress", "t1")], 5))
        code, out = self.job("record", "j1", "out", "--released", self.out("t1"))  # nothing is released that isn't in
        self.assertEqual(code, 1, out)
        self.assertIn("t1 isn't in it", out)
        self.assertEqual(self.job("record", "j1", "out", "--released", self.out("nope"))[0], 1)
        self.sh("git push -q origin work/t1:main", "a")
        for _ in range(2):
            rows, out = self.rows()
            self.assertEqual((rows, self.found("t1")[0]["step"]), ([("progress", "t1")], 6))
            self.assertIn("t1: in, not yet released: t1", out)
        self.assertIn("j1: waiting for t1: in, not yet released\n", self.job("status", "j1")[1])
        self.assertEqual(self.job("record", "j1", "0.3 is out", "--released", self.out("t1")), (0, "recorded\n"))
        self.assertIn("j1: all in\n", self.job("status", "j1")[1])
        self.assertIn(" · released", self.job("status", "j1")[1])
        self.assertEqual(self.rows()[0], [("done", "t1")])
        # Changed after that release: the new commit isn't out yet.
        self.put({"briefs/t1/review-2.md": f"LAND {self.again('t1')}\n"})
        self.sh("git push -q origin work/t1:main", "a")
        self.assertEqual((self.rows()[0], self.found("t1")[0]["step"]), ([("progress", "t1")], 6))

    def test_board_released_after_the_close(self):
        self.change("t1")
        self.release("t1")
        self.job("record", "j1", "go")
        self.page(("progress", "t1", {"step": 3, "note": "by hand", "follows": "z"}))
        self.sh("git push -q origin work/t1:main", "a")
        self.job("record", "j1", "in", "--close")
        for _ in range(2):
            self.assertEqual(self.rows()[0], [("progress", "t1")])
            self.assertEqual([self.found("t1")[0][k] for k in ("step", "note", "follows")], [6, "by hand", "z"])
        self.assertIn("j1: closed; in, not yet released: t1\n", self.job("status", "j1")[1])
        before = self.state("STATE.md").split("## Jobs")[1]
        self.assertEqual(self.job("record", "j1", "0.3 is out", "--released", self.out("t1"))[0], 0)
        self.assertEqual(self.state("STATE.md").split("## Jobs")[1], before)  # the job stays closed
        self.assertIn("j1: closed\n", self.job("status", "j1")[1])
        self.assertEqual(self.rows()[0], [("done", "t1")])

    def test_board_unreleased_never_on_the_page(self):
        self.change("t1")
        self.release("t1")
        self.sh("git push -q origin work/t1:main", "a")
        self.job("record", "j1", "in", "--close")
        for _ in range(2):
            self.assertEqual((self.rows()[0], self.found("t1")[0]["step"]), ([("progress", "t1")], 6))

    def test_board_row_waits_for_a_release(self):
        """Two briefs, one row; t1's job closed, t2's open. Recorded from another job's page."""
        self.job("record", "j1", "go")
        for id in ("t1", "t2"):
            self.change(id)
            self.release(id, "Row: X1\n")
        self.put({"briefs/j2/job.md": "# Job j2: More\n\n## Log\n", "briefs/t2/brief.md": self.state("briefs/t2/brief.md").replace("Job: j1", "Job: j2") + "\n"})
        self.job("record", "j2", "go")
        self.sh("git push -q origin work/t1:main", "a")
        self.assertEqual((self.rows()[0], self.found("X1")[0]["step"]), ([("progress", "X1")], 5))
        self.job("record", "j1", "in", "--close")
        self.sh("git checkout -q --detach origin/main && git merge -q --no-ff --no-edit work/t2 && git push -q origin HEAD:main", "a")
        self.assertEqual((self.rows()[0], self.found("X1")[0]["step"]), ([("progress", "X1")], 6))
        self.assertEqual(self.job("record", "j2", "out", "--released", self.out("t2"))[0], 0)
        rows, out = self.rows()
        self.assertEqual((rows, self.found("X1")[0]["step"]), ([("progress", "X1")], 6))
        self.assertIn("X1: in, not yet released: t1", out)
        self.job("record", "j2", "in", "--close")
        self.assertEqual(self.rows()[0], [("progress", "X1")])
        self.assertEqual(self.job("record", "j2", "out", "--released", self.out("t1"), "--released", self.out("t2"))[0], 0)
        self.assertEqual(self.rows()[0], [("done", "X1")])

    def test_board_closed_not_in_never_on_the_page(self):
        self.change("t1")
        self.row("t1")
        self.change("t2")
        self.row("t2")
        self.change("t3")
        self.sh("git push -q origin work/t1:main", "a")
        self.job("record", "j1", "half", "--close")
        rows, out = self.rows()
        self.assertEqual(rows, [])
        self.assertIn("note: X1: not done, not in and in no open job: t2\n", out)
        self.assertIn("note: t3: not done, not in and in no open job: t3\n", out)

    def test_board_release_brings_no_row_back(self):
        """Rows taken off "done" by hand stay off when another brief of their closed job is released."""
        for id in ("t1", "t2"):
            self.change(id)
        self.release("t1")
        self.sh("git checkout -q --detach origin/main && git merge -q --no-ff --no-edit work/t1 && git merge -q --no-ff --no-edit work/t2 && git push -q origin HEAD:main", "a")
        self.job("record", "j1", "in", "--close")
        self.assertEqual(self.rows()[0], [("progress", "t1"), ("done", "t2")])
        self.page(("progress", "t1"))
        self.assertEqual(self.job("record", "j1", "0.3 is out", "--released", self.out("t1"))[0], 0)
        self.assertEqual(self.rows()[0], [("done", "t1")])
        self.assertIn("0.3 is out", self.state("briefs/t1/released.md"))

    def test_released_names_the_commit(self):
        """The release was cut at A; t1 lands again as B before it's recorded."""
        self.change("t1")
        self.release("t1")
        self.job("record", "j1", "go")
        self.sh("git push -q origin work/t1:main", "a")
        cut = self.out("t1")
        new = self.again("t1")
        self.put({"briefs/t1/review-2.md": f"LAND {new}\n"})
        self.sh("git push -q origin work/t1:main", "a")
        for said, why in ((cut, "t1 isn't in it"), ("t1", "t1@<full commit>"), ("t1@" + "a" * 40, "no commit"), ("t1@main", "t1@<full commit>")):
            code, out = self.job("record", "j1", "out", "--released", said)
            self.assertEqual(code, 1, out)
            self.assertIn(why, out)
        self.assertEqual(self.rows()[0], [("progress", "t1")])
        # Released from a later commit that holds it; and one it was taken out of doesn't.
        self.sh("git checkout -q --detach origin/main && git commit -q --allow-empty -m more && git push -q origin HEAD:main", "a")
        good = self.out("t1")
        self.sh("git revert --no-edit -m 1 HEAD^ && git push -q origin HEAD:main", "a")
        self.assertEqual(self.job("record", "j1", "out", "--released", self.out("t1"))[0], 1)
        self.sh("git revert --no-edit HEAD && git push -q origin HEAD:main", "a")
        self.assertEqual(self.job("record", "j1", "out", "--released", good)[0], 0)
        self.assertEqual(self.rows()[0], [("done", "t1")])

    def test_landed_again_after_the_release(self):
        self.change("t1")
        self.release("t1")
        self.sh("git push -q origin work/t1:main", "a")
        self.job("record", "j1", "in", "--close")
        self.job("record", "j1", "out", "--released", self.out("t1"))
        self.assertEqual(self.rows()[0], [("done", "t1")])
        self.put({"briefs/t1/review-2.md": f"LAND {self.again('t1')}\n"})
        self.sh("git push -q origin work/t1:main", "a")
        self.put({"STATE.md": self.state("STATE.md").split("## Landed recently")[0] + "## Landed recently\n-\n"})  # closed long ago
        for _ in range(2):
            self.assertEqual((self.rows()[0], self.found("t1")[0]["step"]), ([("progress", "t1")], 6))
        self.assertIn("j1: closed; in, not yet released: t1\n", self.job("status", "j1")[1])
        self.job("record", "j1", "out", "--released", self.out("t1"))
        self.assertEqual(self.rows()[0], [("done", "t1")])

    def test_done_when_in_other_words(self):
        self.change("t1")
        self.release("t1")
        brief = self.state("briefs/t1/brief.md")
        self.job("record", "j1", "go")
        self.sh("git push -q origin work/t1:main", "a")
        for words, section in (("Released.", "progress"), ("released (0.3)", "progress"), ("it's out", "done")):
            self.put({"briefs/t1/brief.md": brief.replace("when: released", "when: " + words) + "\n"})
            rows, out = self.rows()
            self.assertEqual(rows, [(section, "t1")])
            self.assertEqual("t1: \"Done when: it's out\" counts for nothing" in out, section == "done")


if __name__ == "__main__":
    unittest.main()
