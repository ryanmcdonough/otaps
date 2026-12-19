# How much can you tell from a project’s history?

**OTAPS · Engineering practices and development history · v0.5**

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

A team may have dealt with most of this privately. A public announcement on Wednesday and a release on Tuesday tell you when those two things happened. You still don’t know when somebody first reported the problem or how quickly the team responded. Keep anything sensitive private and follow the [disclosure guidance](SECURITY.md).

## Come back after the next release

Use the same selection rule and the same question. If two of the three changes you could follow last time left you guessing which version to install, and this time all four included upgrade instructions, that’s a useful observation to share. Include both denominators, anything you couldn’t see, changes in who was doing the work and any overlap. If you’ve gone back to the same issue, describe what’s happened to it since. Counting it twice would give a fairly odd impression of how often the problem occurs.

For a short review, put the most useful example under maintenance. For a fuller account, use the [history worksheet](templates/history.md) and compare it with the [worked example](reviews/history-example.md). The [optional collector](COLLECTING.md) saves some of the legwork if you’ve got a checkout or access to GitHub.
