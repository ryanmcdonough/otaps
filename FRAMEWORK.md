# Open Technology Assurance for Professional Services

OTAPS · Review method · Version 0.5.0

If I’ve asked you to have a look at some software for me, the most useful thing you can do early on is establish how far I’m proposing to go with it. I might be looking for something to demonstrate at a team meeting on Friday, whereas you might be under the impression that I’d like you to take responsibility for running it for the next five years. We’re likely to have quite different views on how long the review ought to take.

## How far do you need to go?

For a **first look**, use the [practical guide](GUIDE.md) and [one-page template](templates/project-review.md) to describe who’d use the software and what they’d use it for. Include the version you looked at, what you read, what you managed to try and where you ran out of information. You can quite reasonably get to the end of that exercise without having installed anything.

If the answer to a particular question would materially change somebody’s decision, that’s usually where I’d start a **full review**. Keep the first page, as it’s probably the bit most people will read, and add the relevant scenarios and engineering observations. Anyone wanting to repeat the exercise will need the configuration, identities, version and review date, along with a record of what you actually tested. The [technical instructions](RUNNING.md) cover the optional structured report and how to check it.

An **adoption decision** brings the firm’s own arrangements into the conversation. Somebody else may have done an excellent job of establishing what happens to a document in a standard installation, but if you’ve changed the storage provider and introduced your own AI service, it’s worth being quite specific about which bits of their work you can still rely on. The [handoff](templates/adoption-handoff.md) and [supporting catalogue](adoption-annex/FRAMEWORK.md) help you work through the engineering, licensing, security and operational questions with the people who’ll be responsible for the service.

## Project observations

| Question | Strong evidence | Interpret carefully |
|---|---|---|
| Can the intended reader get started? | An observed attempt, prerequisites, sample input and a checkable result | The reviewer's technical experience can hide friction. |
| Can a contributor identify the current design? | Consistent guidance, decisions, defaults and observed behaviour | Historical disagreements may already be resolved. |
| Would the tests catch a consequential error? | A worked failure, specific assertion and evidence of execution | A passing suite can still skip the important case. |
| Could someone else take over? | A traceable fix through review, release and upgrade, plus an independent handover attempt | Public activity alone gives limited insight into private arrangements. |

For each question, tell the reader what you found, where you found it, why it matters and what you’d check next. If you’ve found something which casts doubt on your initial conclusion, include it, particularly where the maintainer’s been able to explain a decision that looked a little odd when you first came across it.

I’d be very wary of trying to establish how much thought somebody’s put into a project from how quickly they’ve built it, how much documentation they’ve produced or whether they’ve used AI. Following one decision through to the point at which it affects somebody using the software gives you something considerably more useful to write about.

### Engineering practices and development history

If you’re relying on the way a project handles changes, [follow one through to release](HISTORY.md) and keep the [history worksheet](templates/history.md) alongside your evidence. Include the strongest observation under maintenance in the structured review. Explain why the change mattered for the task, what was reviewed, how the reported problem was resolved and what you could establish about the version a user would receive. Keep any gaps explicit. Repository metadata alone can support an inspection finding. You’ll need separate evidence to say what the software actually did.

## Profiles and coverage

You’ll only need to review the project’s documentation, engineering, testing and maintenance once, even if several teams are considering using it. Where it’s worth repeating the exercise is with the work itself, as you’ll see in the [profile guide](profiles/README.md).

### Legal services

| Profile | Scope |
|---|---|
| Matter boundaries (MAT) | Matter access, information barriers and derived copies |
| Client processing restrictions (POL) | Client policies, background jobs and external providers |
| Document lifecycle (LIF) | Holds, deletion, closure and restoration |
| Legal output integrity (OUT) | Extraction, missing facts, citations and untrusted instructions |
| Delegated accountability (ACC) | Support, collaboration, approval and audit |

### Corporate and governance services

An administrator might be able to prepare a filing for one company in a group, have no responsibility for another and need somebody else to sign off the work. Start with a particular company and date, then follow a change of authority, a correction to the register or a transfer of ownership through to the records a colleague would use. Explain which rules you put into the example and what you observed the application doing with them.

### Cross-service checks

Where both teams act for the same client, I’d follow a document from the point at which somebody shares it to the point at which the person receiving it no longer needs it. If they’ve produced a summary in the meantime, include that in the exercise as well, checking both what each person should still be able to do and what they should now be prevented from doing.

## Whose expectation are we testing?

There’s a difference between a developer saying their application supports information barriers and a reviewer deciding that, for the work they have in mind, it would need to. Either can give you a very good reason to run a test from [the catalogue](assurance-suite/cases/cases.yaml), but the distinction matters when you come to write up the result. A project designed for one person working on their own laptop may never have set out to manage access to a shared matter.

Include the source of the expectation and the circumstances in which it applies, whether that’s a product claim, a client instruction, a professional requirement, a firm policy or your own engineering judgement.

## Evidence and judgement

Record the exact release you tested and use fictional information and mock providers in an environment you’re authorised to test. Before taking any comfort from the fact that somebody can’t get into a particular matter, establish that a colleague with the right permissions can get into it.

We managed to get this slightly wrong in an earlier version of OTAPS. If the person running an extraction test can’t open the subscription agreement, it’s reasonable to say the result’s inconclusive, whereas if they can open it and the software returns £125 against a commitment of £125,000, you’ve got a very conclusive answer indeed.

Record what you know about the capability using `claimed`, `available`, `absent`, `unknown` or `outside_scope`. Keep that separate from the result of the exercise, as it’s perfectly possible to establish that a feature exists without knowing how well it works.

| Outcome | Meaning |
|---|---|
| demonstrated | Observations meet the expectation for tested paths. |
| contradicted | Observations conflict with an expectation. State whose expectation. |
| inconclusive | Setup, positive control, observation or execution was inadequate. |
| not_tested | Applicable case was not executed. |
| capability_gap | A relevant capability is confirmed absent. Describe the affected use. |
| not_applicable | Case falls outside the intended workflow. Give the reason. |

Use **E0** where you’ve been unable to verify a claim, **E1** where you’ve got an assertion to go on and **E2** where you’ve inspected the relevant code or configuration. **E3** means you’ve tested the behaviour, whilst **E4** means you’ve verified it in the intended deployment.

It’s worth recording how you got your result alongside the result itself. If you’ve watched what happens when somebody clicks ‘Summarise’, that leaves open the question of what happens to documents the system processes overnight. Similarly, running the examples supplied with OTAPS tells you how our fictional application behaves, however closely it might resemble the one you’re considering.

## Writing up the review

I’d like to come away from a review knowing what I can reasonably rely on, what would give you pause and what might change your mind. Give credit where it’s due, but keep the conclusions separate so that a particularly good set of instructions can’t compensate for a failure to keep client information confidential.

Follow the [responsible disclosure guidance](SECURITY.md) for sensitive findings and give maintainers the opportunity to correct anything you’ve misunderstood. When a fix is available, repeat the exercise against an identified release and record what’s changed, leaving the decision about using that release with the firm that’ll be running it.

