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

