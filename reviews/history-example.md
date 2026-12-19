# Can I still see yesterday’s board summary?

**Fictional review · Board Papers 1.2.1 · 5 November 2026 · Cross-service**

I’d be happy to use the team’s example to show someone how temporary sharing works. Before I used it for a board pack I’d want to see what happens if the administrator opens a summary they saved yesterday, once their permission to read the advice has expired. The example covers opening the original document and it’s perfectly possible to get that right whilst still displaying the summary.

## What I followed

I picked issue 17 and pull request 42 because they cover that handover. Both were supplied for this exercise and I don’t know how many other changes there were. The [fictional snapshot](history-example.json) records the events. The following three short extracts are additional invented evidence for the exercise. They’re the only information I had about the content of the change.

| Ref | Material supplied |
|---|---|
| A | Issue 17. “When my permission expires I can still see the advice in yesterday’s summary. I still need the company record.” |
| B | Comparison of the reviewed revision aaaaaaa with bbbbbbb. Ten of the fourteen files in the overall change are generated. The last revision changes how the summary is retrieved and keeps the existing document check. |
| C | Check 93, supplied test extract. “Open original after expiry, expect access denied.” The supplied extract ends there. |

The author linked the change to the problem and I could follow it as far as the merge. There were ten recorded commit times between 09:00 and 09:45 UTC on 2 November, so nine five-minute gaps. The detail I’d go back to is review 71 at 09:40. It records approval against aaaaaaa, whereas the change to the summary in B appears in bbbbbbb. Check 93 passed on that later revision at 09:48, a minute before the merge. I couldn’t establish from C whether it exercised the route the administrator had actually used. Another test or a conversation outside GitHub could quite reasonably answer that question.

I could see a pull request rule on main when the records were gathered. The separate branch protection request was unavailable and I couldn’t establish what was compulsory on 2 November. One approval from a different account also leaves me with very little to go on about who else could put out a release.

Issue 17 closed against the merge commit. The fictional notice FICTIONAL-01 identifies 1.2.1 as patched and the release is dated 3 November, a day before the notice. Neither record connects that particular merge to the distributed package. I haven’t seen a backport decision, upgrade instructions or evidence from an existing installation. I’d ask for the link from the merge to the release and an example covering a summary created before the upgrade.

## What would settle it

Give the administrator temporary access to fictional advice, generate the summary and let the permission expire. On the upgraded version, try the saved summary and search results as that same person, then check they can still open the company record and the lawyer can still read the advice. Record what each person sees. If there’s already a result for that example, I’d start there.

This is an inspection exercise. No product was run and no exposure has been demonstrated. You can reproduce the event record from the offline test in `tests/test_history.py`.
