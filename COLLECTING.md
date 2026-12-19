# Collecting evidence for a history review

You can fill in the worksheet from a browser. If you’d like to keep a dated record, the optional Python 3.11+ script has two collection modes and a comparison command. Run it yourself from a trusted copy of OTAPS, outside the project under review. The Claude plugin includes the same script at `tools/history.py`. The assistant doesn’t need shell access, credentials or permission to contact GitHub.

Create a private directory first. The commands below use a folder called `local-assessments`, which this repository ignores. Use UTF-8 for saved JSON. Review the output before giving it to anyone, including a hosted assistant. Project names, branches, release tags, timestamps and commit identifiers can identify work and individuals even when the text of their comments has been omitted. Keep the raw evidence private and agree when to delete it.

### An existing local checkout

```sh
mkdir local-assessments
python scripts/history.py local /path/to/authorised/checkout --limit 30 > local-assessments/local.json
```

Use a trusted Git installation and an isolated copy for unfamiliar projects. The script reads the committed tree and records up to 30 first-parent commits by default, capped at 500. It doesn’t run the project, install packages or fetch missing objects. It excludes uncommitted work and reports shallow history. The filename counts use common names and can miss other conventions. Read what the files actually say. First-parent history can omit branch commits and will rarely be enough to reconstruct a pull request.

### A selected GitHub sample

Use this only for a repository you’re authorised to inspect and an already authenticated GitHub CLI with the least access needed. This is the command that contacts github.com. Replace OWNER/REPO and the example numbers. Repeat either flag to select up to 20 items in total. Without flags you’ll only get repository-level evidence.

```sh
python scripts/history.py github OWNER/REPO --pr 42 --issue 17 > local-assessments/before.json
```

The script makes GET requests for the default branch’s current rule types and classic protection, releases, published advisories and the selected items. It reads PR metadata, commit dates, file names, submitted review records, check runs on the observed head and issue timelines. It keeps selected fields and counts. It omits file names, patches, titles, descriptions, log text, email addresses, logins and comment bodies from its output. GitHub may return some of those in the underlying responses. Review accounts are numbered afresh within each PR. Do not match those numbers between PRs.

- Check `coverage` first. An unavailable route can mean permissions, a missing resource, a rate limit or a failed request. A returned empty list says only what that endpoint showed. If the initial repository request fails, the command stops.
- Lists are limited to the first page of up to 100 entries. A full page is marked `possibly_partial`. Check counts against the PR totals and the check total. The snapshot can change between requests. Confirm disputed events against their original records.
- Dates are sorted separately for each clock. A span covers the returned dated records. A missing timestamp, fewer than two dates or a partial sample limits what you can say. The recorded PR head can differ from a merge result or tested merge-queue revision.
- Read the original PR description, the relevant difference between revisions, review discussion, resolutions, workflow conditions, job logs and actual test assertions separately. A check run only covers the revision and job shown. Status contexts, reruns, bypasses and off-platform work may be missing. An approval may be superseded or dismissed. `before_merge` means strictly earlier. Equal timestamps leave ordering unresolved.
- Confirm the PR base against the default branch. Rules at collection time are a starting point. You’ll need the applicable parameters, exceptions and historical record to establish enforcement. A matching release tag and advisory won’t establish which build anybody installed.

### Compare two collections

Repeat the GitHub command later with the same selection, saving to `after.json`. Then run the following locally.

```sh
python scripts/history.py compare local-assessments/before.json local-assessments/after.json > local-assessments/change.json
```

The comparison lists changes in visible records and coverage. Check for selection changes, missing routes and overlap before drawing conclusions. Revisit a specific issue or PR against the original dates. For a fresh sample across releases, record the population, selection method and denominators yourself. Neither mode measures development effort or produces a score.

### Technical references

[Git log](https://git-scm.com/docs/git-log) and [rebasing](https://git-scm.com/docs/git-rebase) explain the two clocks. The [GitHub CLI](https://cli.github.com/manual/gh_api) makes the calls described in GitHub’s documentation on [pull requests](https://docs.github.com/en/rest/pulls/pulls), [reviews](https://docs.github.com/en/rest/pulls/reviews), [checks](https://docs.github.com/en/rest/checks/runs), [issue timelines](https://docs.github.com/en/rest/issues/timeline), [rules](https://docs.github.com/en/rest/repos/rules), [branch protection](https://docs.github.com/en/rest/branches/branch-protection) and [published advisories](https://docs.github.com/en/rest/security-advisories/repository-advisories).
