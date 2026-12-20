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

Use the [decision record](templates/decision-trace.md) to bring together what the project says should happen, how the version you downloaded is configured by default and what you actually saw when you tried it. Include the terms you searched for and the versions and files you covered. If you got as far as establishing that the guidance conflicts and couldn’t verify the behaviour, that’s still a useful finding.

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

The [history guide](HISTORY.md) goes a little further into this, including what you can reasonably infer from ten commits five minutes apart and how to establish which version somebody actually reviewed.

## Writing it up

“Poor documentation” gives the maintainer a fairly substantial job to do and very little indication of where you’d like them to start. If you spent half an hour establishing whether a document could leave your laptop, explain where you eventually found the answer and where you’d have expected to find it.

| What you found | What you can reasonably say | Where I’d look next |
|---|---|---|
| The home page promises local processing, but a sample configuration lists a hosted provider. | The example leaves the behaviour of a default installation unclear. | Check the release defaults and observe a mock provider when the local model is unavailable. |
| A later decision explicitly retires the fallback and the current guidance agrees with the behaviour you tested. | You could establish when the change took effect and reproduce it on a fresh installation. | Check whether upgrading an older installation preserves its previous settings. |
| A maintainer fixed a citation error and added a test using two conflicting versions of the document. | The next contributor has a working example of the original problem. | Find out who else can release a fix if that maintainer is unavailable. |

Give the reader a fair account of what worked, where you’d have reservations and what would change your mind. If the maintainer offers an explanation you hadn’t considered, include it and, where you can, go back and try the example again. How long the project took to build and how much AI was involved are things you’re unlikely to establish from reading the repository.

Keep the conclusions about the task, the experience of using the software and the work involved in maintaining it separate. I’d quite happily recommend a particularly good guide to someone who was struggling to get started, even if the answer they’d find halfway down the page ruled the product out for their client.
