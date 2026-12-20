# Open Technology Assurance for Professional Services

**OTAPS · v0.6.0 · Working draft**

If you’ve been sent a link to an open-source project and asked whether it’s any good, it’s worth finding out what the person who sent it to you was hoping to do with it. A lawyer and a corporate administrator working for the same client might be equally enthusiastic about how easy it is to find a piece of legal advice, right up until they discover that they can both find it.

OTAPS is a practical guide to reviewing software for legal and governance work. You can make a useful start with a browser, a blank page and an example from somebody who’d actually use it.

## Choose a starting point

| What you need | Open this |
|---|---|
| A quick explanation for a colleague | [One-page overview (PDF)](downloads/OTAPS-Overview-v0.6.pdf) |
| A walk through a review, with examples | [Reviewer’s handbook (PDF)](downloads/OTAPS-Handbook-v0.6.pdf) |
| Somewhere to record evidence and follow up findings | [Assessment workbook (Excel)](downloads/OTAPS-Assessment-v0.6.xlsx) |
| Something to circulate for discussion | [Editable report (Word)](downloads/OTAPS-Report-Template-v0.6.docx) or [completed fictional example (Word)](downloads/OTAPS-Board-Papers-v0.6.docx) |

Download the file you want and save a private working copy. You can do a first review with just the report. The [pack notes](downloads/README.md) explain how the files fit together.

## Start with one real task

1. **Read the project as a newcomer.** Follow the route offered to its intended user. Write down the first decision you couldn't make and the information you needed.
2. **Follow one important promise.** Pick something that matters to the user, such as “processes files locally”. Compare the instructions, defaults, design decisions and tests. Record which parts you've seen working.
3. **Look at the last change that mattered.** Find how the team handled a mistake, a change in direction or a new release. Could somebody else pick up the work tomorrow?

The [practical guide](GUIDE.md) walks you through an example and there’s a [one-page template](templates/project-review.md) you can use to write up what you found. If you’re wondering how much you can learn from doing this to your own software, [we tried it on an earlier version of OTAPS](reviews/previous-release.md).

If you’d like to see how much you can learn from a pull request, [follow a change through to release](HISTORY.md). In the [board papers example](reviews/history-example.md), someone approved the change and the tests passed. There’s still one fairly specific question I’d want to ask before using it.

## Choose the work you want to examine

You can start with one example from the [profile guide](profiles/README.md), whether that’s checking who held office on the date of a board meeting or establishing which version of an agreement a summary relied on. Where both teams act for the same client, I’d also look at what happens to information they’ve shared once the piece of work they needed it for is finished.

## Go further where the evidence matters

| What you want to do | Where to go |
|---|---|
| Understand the thinking behind the project | [Introductory essay](article/the-source-code-is-available.md) |
| Write a reproducible public review | [Evidence and reporting method](FRAMEWORK.md) |
| Test a workflow with fictional clients and entities | [Assurance scenarios](assurance-suite/README.md) |
| Run the examples or check a report | [Technical instructions](RUNNING.md) |
| Decide whether your organisation can operate the software | [Adoption handoff](templates/adoption-handoff.md) and [supporting checks](adoption-annex/FRAMEWORK.md) |

## Take a copy

If you’d like to work through a review away from GitHub, the [practical guide in one file](downloads/OTAPS-Practical-Review-Guide-v0.6.md) brings together the examples, profiles and worksheets. The [Claude Code plugin ZIP](downloads/OTAPS-Claude-Review-Plugin-v0.6.zip) is available separately if you only need the plugin.

## AI-assisted assessments

If you use Claude Code, there’s an [optional plugin](integrations/claude/README.md) to help you follow decisions through the repository, collect references and put together a first draft. You’ll still need to check the conclusions for yourself, and you can use the whole framework without installing the plugin.

Keep sensitive observations private and follow the [disclosure guidance](SECURITY.md) before sharing findings. A public review can tell you a great deal about the version somebody tested, whereas the decision to use it in your own organisation rests with the people responsible for that deployment.

[Changes](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Governance](GOVERNANCE.md) · [Licences](LICENSE.md)
