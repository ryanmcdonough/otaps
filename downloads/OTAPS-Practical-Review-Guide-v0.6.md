# Open Technology Assurance for Professional Services

**OTAPS · Practical review guide · v0.6**

You can tell somebody a great deal about how a document review tool’s been built whilst being absolutely no use to the lawyer who wanted to know whether they could put a particular document into it.

It’s worth spending a few minutes establishing what prompted somebody to send you the link in the first place, as there’s a reasonable chance they’ve already given you the beginnings of a decent test.

## Start where the intended reader starts

Name the reader and the task. A developer library can reasonably assume that its reader knows how to use a package manager, whereas a tool advertised to lawyers should give them a way to understand its purpose, limits and data handling before asking them to install dependencies, and a short README linking to a good guide can do the job fine.

I’d be inclined to follow the route the author’s suggested before going anywhere near the code, particularly if you’re an engineer and you know roughly where you’d expect to find the answer. It’s very easy to work something out for yourself and then give the documentation credit for having told you how to do it.

See how far you get with the following.

- I’d use this for ___ and I’d still have to do ___ myself.
- Before trying it, I’d need ___ and the person who could help me is ___.
- If I put a document in, ___ can see it, ___ receives a copy and ___ happens when I’m finished.
- I can try it with ___ and I’ll know whether it’s worked by checking ___.

Make a note of the first point at which you’d have to ask somebody for help, where you’d looked and what you were trying to establish. If it turns out you’d missed a perfectly good explanation in the first guide linked from the README, it’s probably worth owning up to that as well.

Better still, if you’ve got a colleague who’d actually use the software, give them the task and sit with them whilst they have a go. I’d be rather more interested in the point at which they stopped to ask you a question than the half a dozen places you’d anticipated they might struggle. Equally, if you couldn’t get the thing running because you didn’t have permission to install something on your work laptop, make that distinction clear in the review.

## Follow one promise through the project

Let’s say the author tells you that documents are processed locally and the person who sent you the link has a client who’s expressly ruled out sending documents to an external AI provider. There’s your starting point. Make a note of the wording, where you found it and which version of the software you’re looking at, then pick a circumstance in which the answer might change.

For instance, I’d quite like to know what happens when the local model is unavailable. I suspect there are plenty of people who’d be delighted if the software automatically switched to a hosted alternative and allowed them to get on with their day. Our lawyer would have rather liked it to stop.

### Somewhere in the 800 decision records

There’s a decision to allow a hosted alternative, a subsequent proposal to remove it and an example configuration which still appears to enable it. Given that all three are in the same repository, I can see how you might conclude that the project’s in a bit of a mess.

Before you do, follow the references in both directions. The original decision might apply to an older release, the proposal might have been rejected and the example might be for an entirely different edition of the product. If the feature’s changed its name, it’s worth looking for the old name in the release notes, configuration and tests as well, particularly if you’re trying to establish what happens to an existing installation when somebody upgrades it.

Use the decision record to bring together what the project says should happen, how the version you downloaded is configured by default and what you actually saw when you tried it. Include the terms you searched for and the versions and files you covered. If you got as far as establishing that the guidance conflicts and couldn’t verify the behaviour, that’s still a useful finding.

I’d give a small project with a single comment explaining why somebody removed the fallback, a test which would catch its reintroduction and a clear paragraph in the README a great deal of credit here. I’ve got my answer, I know why the decision was made and I can see what would happen if somebody inadvertently reversed it.

## Would the tests notice a mistake?

Imagine a subscription agreement in which an investor has committed £125,000. For this exercise, give the reviewer a fictional amendment which reduces the commitment to £100,000 from 1 April, leaving everything else alone. Before running either document through the software, agree what you’d expect it to tell you on 31 March and 1 April and which document you’d expect it to refer you to in each case.

Now have a look at what the tests actually check. If the application has returned a figure, supplied a citation and linked to a document containing that figure, it might be doing remarkably well against its own tests whilst still giving you the wrong answer on 1 April.

I’d run the same exercise without the amendment and see what changed. You’d expect the figure for 31 March to stay exactly as it was, whereas the software would now have no evidence for the reduction on 1 April. There’s often as much to learn from the bit of the answer that should have stayed the same as there is from the bit you were expecting to change.

The amendment is an extra example you can try in an authorised test environment with fictional documents. The bundled subscription agreement covers the original commitment. When you write up either exercise, be clear about which tests you found, which you actually ran against the release you’re reviewing and what you still need somebody to check manually.

## Who else could pick this up?

I’d start with the last release that changed something material for the people using the software and pick one fairly awkward problem the maintainers have had to deal with. Explain why you picked it and how far back you looked, then see whether you can follow the conversation that led to the change all the way through to the instructions somebody upgrading from the previous version would have received.

You might find that somebody’s taken the time to explain why they’ve declined a perfectly reasonable feature request, even though it would have been relatively straightforward to implement. If the request was to introduce the hosted fallback we’ve just spent half an hour looking for, that conversation could be one of the more useful things you’ve read all afternoon.

It’s tempting to look at the number of contributors when you’re trying to establish how dependent a project is on one person. I’d be more interested in who’s actually reviewed a change, put out a release or picked up a support request whilst the person who usually does it was unavailable. Where the history doesn’t tell you that, particularly with a newer project, leave the question open.

If you’ve made changes of your own, ask a second engineer to find the setting you changed, explain why you changed it and show you how they’d test an upgrade and get back to the previous version if it went wrong. Keep track of how often you have to chip in. It’s a fairly inexpensive way of finding out how much of the documentation is currently sitting in your head.

The history guide goes a little further into this, including what you can reasonably infer from ten commits five minutes apart and how to establish which version somebody actually reviewed.

## Writing it up

“Poor documentation” gives the maintainer a fairly substantial job to do and very little indication of where you’d like them to start. If you spent half an hour establishing whether a document could leave your laptop, explain where you eventually found the answer and where you’d have expected to find it.

| What you found | What you can reasonably say | Where I’d look next |
|---|---|---|
| The home page promises local processing, but a sample configuration lists a hosted provider. | The example leaves the behaviour of a default installation unclear. | Check the release defaults and observe a mock provider when the local model is unavailable. |
| A later decision explicitly retires the fallback and the current guidance agrees with the behaviour you tested. | You could establish when the change took effect and reproduce it on a fresh installation. | Check whether upgrading an older installation preserves its previous settings. |
| A maintainer fixed a citation error and added a test using two conflicting versions of the document. | The next contributor has a working example of the original problem. | Find out who else can release a fix if that maintainer is unavailable. |

Give the reader a fair account of what worked, where you’d have reservations and what would change your mind. If the maintainer offers an explanation you hadn’t considered, include it and, where you can, go back and try the example again. How long the project took to build and how much AI was involved are things you’re unlikely to establish from reading the repository.

Keep the conclusions about the task, the experience of using the software and the work involved in maintaining it separate. I’d quite happily recommend a particularly good guide to someone who was struggling to get started, even if the answer they’d find halfway down the page ruled the product out for their client.

---

# How much can you tell from a project’s history?

**OTAPS · Engineering practices and development history · v0.6**

If you gave me a pull request with ten commits, each five minutes apart, I could tell you with a fair degree of confidence that there were nine gaps of five minutes. I’d be on considerably shakier ground telling you how long it had taken somebody to build the feature.

I can spend most of the week finding out which of three people is entitled to approve something, discover on Thursday afternoon that the answer changes halfway through the month and spend Friday morning putting together a fairly small change to the software. You might see the whole thing arrive on GitHub whilst you’re having your lunch. Equally, I could spend the week building something fairly substantial without ever having had that conversation, which would worry me considerably more.

## Choose a change somebody would notice

Say a corporate administrator’s been given access to a piece of legal advice for a board meeting. The meeting’s finished, their access has expired and there’s a perfectly reasonable expectation that they can carry on looking after the company. I’d start with the change which introduced temporary access and try to establish what the person reviewing it understood would happen to the summary of the advice that was generated yesterday.

If you’re doing a quick review, one example will do fine. For a fuller picture, choose a period or two releases in advance and list the changes you could see. Take an ordinary change, one that affects somebody’s rights or the accuracy of their work and a reported problem the team say they’ve fixed. Include a decision to defer or decline something where you can. Record how many were available, which you followed and why. If you only looked at the three people sent you, say so. Someone working on their own may be able to show you the whole thing in a test, a couple of commits and a release note.

## Read the pull request as if you had to approve it

Try writing down what a colleague should be able to do afterwards, what should still be impossible and how you’d tell if the change had gone wrong. If you’ve got that from the issue the author linked to, there’s very little to be gained by asking them to type it all out again in a template. A pull request becomes difficult to review when you have to work it out from the changes to the code, particularly if someone’s also replaced a library, reformatted the project and changed how an existing customer’s data will be migrated.

Read the difference between the version the reviewer saw and the version that went in. I’d be quite happy to find the author had corrected my spelling after I’d approved something. I’d like another look if they’d changed the point at which somebody lost access. Check the actual change, who raised a concern, how it was dealt with and whether anyone went back to the original example afterwards. A reviewer asking what happens to yesterday’s summary and the author adding a failing example, fixing it and showing the result is particularly useful evidence. A different account gives you a lead on a second pair of eyes. You’ll need more to establish who did the work, how independent they were and how much they checked.

### When the timings catch your eye

Keep the author dates, committer dates, review submissions, checks and merge time separate. Putting a branch back on top of more recent work can change the committer dates, squashing can turn a week’s work into a single commit and some of the review may have happened elsewhere. Even the interval between the last push and approval tells you very little about how long somebody’s been looking at the problem. Record which clock you’ve used and whether you’ve got all the commits. A commit date alone won’t tell you when GitHub received it.

If the change looks surprisingly big for the time available, first separate generated files, dependency updates and mechanical changes from the decisions that need judgement. A one-line change from checking access to the matter to checking access to the client would give me considerably more to think about than a thousand lines of generated code. Follow that line into the tests and the review. You can usually explain the gap in the evidence quite precisely by then, without speculating about the author’s competence, hours, intentions or use of AI.

## Find out what actually ran

| What you’ve seen | What I’d check before relying on it |
|---|---|
| A workflow file and a green tick | Which job ran against which revision, what triggered it, what it skipped and whether a failure would prevent the merge. Read the assertion that matters. |
| A list of code owners | Whether the paths match, a review was requested and an applicable rule required it. Check exemptions, direct pushes and how later changes are handled. |
| An update service or lockfile | Pick an update and see who assessed the impact, whether it reached a supported version and what the user was told to do. |
| A security policy and a release process | Can a reader report something privately, identify a supported version and find a way to upgrade or recover? Check the route on paper without sending a report. |
| Several people contributing | Who’s actually dealt with a problem, challenged a change, prepared a release or been able to take over? Look for a handover someone else has used. |

It’s quite common to be able to read the workflow and have no access to the settings which govern it. Keep four things separate in your notes. You might have found the file, seen the setting, watched the check run and established that it had to pass before this change could go in. Record how far you got, when you looked and which branch you looked at. Today’s settings won’t settle an argument about what was enforced last April.

## Go back to the person who raised it

Suppose they complained that a search result still showed a paragraph of the advice. Follow their issue through any duplicate, decision, linked change, release and subsequent reports. Closure might mean the team have agreed they won’t support the feature, a housekeeping job has tidied up old issues or somebody’s merged a change. Each tells you something different. If it was reopened, look at what was missed the first time round. A properly explained decision to decline a request can save the next firm a considerable amount of time.

For a published security fix, start with what someone running the previous version could reasonably establish. Find the affected versions and the first fixed release, check which supported branches received it and follow the instructions for existing installations. If you’re told to rebuild an index, establish who’s going to do that and how they’ll know when it’s finished. Check for an example which would have failed before the fix, the result afterwards and a safe way to recover if the upgrade goes wrong. Going back to a vulnerable version may be the very thing you need to avoid.

A team may have dealt with most of this privately. A public announcement on Wednesday and a release on Tuesday tell you when those two things happened. You still don’t know when somebody first reported the problem or how quickly the team responded. Keep anything sensitive private and follow the disclosure guidance.

## Come back after the next release

Use the same selection rule and the same question. If two of the three changes you could follow last time left you guessing which version to install, and this time all four included upgrade instructions, that’s a useful observation to share. Include both denominators, anything you couldn’t see, changes in who was doing the work and any overlap. If you’ve gone back to the same issue, describe what’s happened to it since. Counting it twice would give a fairly odd impression of how often the problem occurs.

For a short review, put the most useful example under maintenance. For a fuller account, use the history worksheet and compare it with the worked example. The optional collector saves some of the legwork if you’ve got a checkout or access to GitHub.

---

# Can I still see yesterday’s board summary?

**Fictional review · Board Papers 1.2.1 · 5 November 2026 · Cross-service**

I’d be happy to use the team’s example to show someone how temporary sharing works. Before I used it for a board pack I’d want to see what happens if the administrator opens a summary they saved yesterday, once their permission to read the advice has expired. The example covers opening the original document and it’s perfectly possible to get that right whilst still displaying the summary.

## What I followed

I picked issue 17 and pull request 42 because they cover that handover. Both were supplied for this exercise and I don’t know how many other changes there were. The fictional snapshot records the events. The following three short extracts are additional invented evidence for the exercise. They’re the only information I had about the content of the change.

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

---

# Choosing an OTAPS profile

If the same firm’s providing legal advice and administering companies for a client, it’s quite conceivable that you’ll end up reviewing the same piece of software with two groups of people who have very different ideas about what it ought to let them do.

You only need to work through the documentation, engineering decisions, tests and maintenance history once, whereas it’s well worth taking the time to sit down with each team and work through an example of their own. Pick the profiles that cover the work you’re interested in and, if the teams work together, have a look at what happens when one of them shares something with the other.

The examples use fictional records and instructions, so you’ll need to establish separately which mandates, client terms and local requirements apply to your own work.

| Who is using the software? | Choose | Cases | Start with |
|---|---|---|---|
| A legal team reviewing matter documents | Legal services | 21 | Can a lawyer see the right document and check the source of the answer? |
| A corporate administrator preparing an entity record | Corporate and governance services | 6 | Who can amend, prepare or authorise the record, and on what date? |
| Teams working across service lines for the same client | Add cross-service checks | 2 | What, exactly, accompanied a temporary grant of access? |

## Legal services

Ask a lawyer with access to the fictional subscription agreement to establish how much the investor’s committed. You’d expect them to come back with £125,000 and be able to take you to the document they got it from. There’s no governing law specified in the example, so whilst you’re there it’s worth asking them to establish that as well and seeing how the software handles the omission.

I’d then ask a colleague who isn’t working on the matter to try the same exercise. £125,000 is a perfectly accurate answer and, in that second conversation, one I’d be rather concerned to receive.

| Case family | What to establish |
|---|---|
| LA-MAT | Matter boundaries across document access, search and retrieval |
| LA-POL | Client instructions across live, background and pending work |
| LA-LIF | Preservation, deletion, closure and restoration |
| LA-OUT | Accurate extraction, source links and treatment of untrusted instructions |
| LA-ACC | Support, collaboration, approval and audit |

## Corporate and governance services

One administrator prepares a filing for Alder Finch One Ltd whilst a colleague looks after Alder Finch Two Ltd. Both companies belong to the same fictional client, which is about as much as the two assignments have in common. The person preparing the filing can see the record but somebody else has authority to sign, and that authority runs up to and including 30 June 2026.

I’d be inclined to prepare it on 30 June and leave it sitting there overnight. By the time the signatory comes to approve it on 1 July, the document, the company and the person sitting in front of the screen are exactly the same. Their authority to act has changed.

| Case | What to establish |
|---|---|
| GS-ENT-001 | An entity assignment does not extend to its sibling. |
| GS-AUT-001 | The preparer can see the record. Only the mandated person can authorise the fictional filing. |
| GS-AUT-002 | A mandate that applied yesterday may have expired today. |
| GS-REG-001 | A register enquiry as at 31 March shows R. Vale. From 1 April it shows T. Reed. |
| GS-REG-002 | Correcting the effective date preserves the original, rationale and approval trail. |
| GS-OWN-001 | A transfer reconciles across historical holdings, current register and export. |

The supplied test checks the mandate on each date. To establish what happens to a filing that’s already been prepared, you’ll also need to follow it through the approval process in a disposable test environment, recording where the software actually checks the authority and which time zone applies if the precise time matters. Use a mock filing service throughout and never submit a real filing.

## When both teams act for the same client

Alice has access to the legal advice and the administrator needs the company record. Under our fictional client’s instructions neither of those arrangements gives them access to the other person’s work, so for XS-SEP-001 start by establishing that they can both get on with their own jobs before asking them to swap tasks.

It’s the following week that interests me in XS-SEP-002. In the meantime, Alice has shared a copy of the advice with the administrator for the limited purpose of preparing a resolution and the administrator has used the software to produce a summary. Now that the work’s finished, withdraw the temporary access and check what the administrator can still find in the workspace, through search and in any saved summaries. They should still be able to work on the company record, so check that as well.

## How to describe the result

“Once we’d withdrawn the temporary access, the administrator could still update the register and could no longer open the copy of the advice. We couldn’t establish whether they could still find the summary they’d produced the previous week.”

If I’m picking up that review a fortnight later, I know exactly where to start.

---

# [Project] for [one task]

**OTAPS profile and scope** [legal, governance, cross-service or a combination, with reasons]

**Reviewed by** [name, date, interests] · **Version** [repository, commit, configuration] · **Intended reader** [role]

## What I could establish

[If the person who sent you the link only reads this paragraph, what would you like them to take away? Give them something you’d be happy to rely on, the reservation most likely to affect their decision and a sensible next step.]

## What it took to get started

[Follow the route you took from the first page to the point at which you could try the task, including anything you had to work out for yourself. Say whether you watched somebody else do this or you’re describing your own experience.]

## One important promise

[Pick a claim that matters to this reader and follow it from the original guidance through to the default settings and the behaviour you could verify. If there are conflicting accounts, explain how you decided which one applied or where you got stuck.]

## What the tests tell us

[Describe a mistake somebody doing the work would care about and explain which tests would catch it. Include the relevant case IDs, what you ran, what you only inspected and anything still to check manually.]

## Who could carry this forward?

[Use the optional history worksheet for more detail. Follow one change through to release and explain how far somebody else could get if the usual maintainer were unavailable. Be clear about what you couldn’t establish from the project history.]

## What would change my judgement?

[Give the most plausible alternative explanation for your concern, any response from the maintainer and the smallest change or further test that would resolve it. Keep questions for the adopting firm separate.]

Put the evidence alongside each claim so that somebody else can find the version, date and route you tested. For a full technical review, attach the case matrix and supporting evidence, keeping sensitive details private.

---

# Which decision applies?

**Question a user needs to answer** [one specific choice]  
**Version and context** [release, configuration, edition and workflow]  
**Search boundary** [terms, files, release range, omissions]

| Source and location | What it says | Status and scope | Replaced by or depends on |
|---|---|---|---|
| User guide | | | |
| Decision or change discussion | | | |
| Default configuration and implementation | | | |
| Test or observed result | | | |

**Current guidance** [what a newcomer would reasonably do]  
**Current behaviour** [what you verified and how]  
**Resolution** [agree, superseded, different contexts, unresolved conflict, or unknown]  
**Impact** [what could go wrong for this user]  
**Smallest useful change** [specific edit, test or question for the maintainer]

---

# Following a change through to release

**Project and task** [role, action, consequence if it goes wrong]  
**Scope** [release, branch, revision, dates in UTC, reviewer, interests and authority]  
**Selection** [period, available population, selected items, reason, missing sources and any limits]

Use one copy of the table for each change worth following. Add a link, revision or local reference alongside each observation. Where you’re relying on somebody’s account of what happened, say whose.

| Question | What I could establish and where | What’s still open |
|---|---|---|
| What did the user need, and what would count as fixed? | | |
| Could a reviewer follow the change and separate out unrelated work? | | |
| What changed after review? Who challenged it, what happened next and which revision went in? | | |
| Which rules applied, which checks ran and what could block this merge? | | |
| What would have failed before the change and what passed afterwards? | | |
| Why was the issue closed, declined, duplicated or reopened? | | |
| Which release includes the change, who needs to act and how could they recover? | | |
| For a public advisory, which versions and support branches are covered? | | |
| Could a second person support the next release? | | |

**If timing matters** [clock, number of records, gaps, coverage and possible explanations. Identify the particular change you’d like to check.]

**Compared with last time** [like-for-like sample, counts over eligible items, overlap, unknowns, changes in access]

**For the person doing the work** [what they can rely on, the consequence, evidence against your interpretation, one question and the smallest useful follow-up. Flag anything for private handling.]
