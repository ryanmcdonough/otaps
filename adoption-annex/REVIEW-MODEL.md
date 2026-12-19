# Distinguishing project review from adoption governance

If somebody’s already taken the trouble to establish how a particular release handles access to matter documents, I’d quite like to be able to make use of that work. How much of it I can use depends on what we’ve changed by the time the application gets anywhere near the people who’ll be using it.

## What another reviewer can establish

In an independent review you can identify the release, explain how you configured it and show what happened in an authorised, isolated installation. You can also give the next person a considerable head start by describing how you built it, what you found in the licence files and how the maintainers have dealt with changes in the past.

For a document review application, I’d follow a fictional document through the various ways somebody can get to it, including search, exports and any AI-generated summaries. It’s worth checking whether the client’s instructions travel with it, what happens to the copies when the original is deleted and how much of that activity you can reconstruct afterwards.

If the author’s only ever intended the application to run on one person’s laptop, explain what that means for a team wanting to share a workspace. You can give the team a perfectly good reason to rule it out for that purpose whilst being entirely fair to the person who built it.

Include the version, configuration, evidence levels, limitations, safe test results and any relevant response from the maintainer. Leave approval of a particular deployment to the organisation responsible for it.

## What we still need to establish ourselves

Suppose we’ve integrated our own identity provider and replaced the application’s search facility with one we already use across the firm. I’d want to revisit the access checks on that search facility, even if the original reviewer had gone to considerable lengths to establish that the standard installation kept matters separate. We’ve changed the very thing they tested.

Use the annex to record what carries across, what you’ve verified independently, where you’ve added a control of your own and what doesn’t apply. Work through the actual client terms, professional obligations, infrastructure, processing locations, support and recovery arrangements with the people who’ll take responsibility for them. That’s where the usage classifications come in, and much of that discussion can quite reasonably stay private.

## Illustrative distinction

| Observation | Independent review | Adoption annex |
|---|---|---|
| Matter search returns an unauthorised synthetic marker | Reproducible project finding for the tested release/configuration | Verify fix or compensating control against local matter policy |
| Project has no built-in SSO | Document supported identity options and limits | Decide whether an approved gateway or identity integration meets requirements |
| Maintainer is a single person | Describe upstream concentration and maintenance history | Accept or mitigate downstream continuity risk |
| Client permits only approved AI processing | Test whether product can enforce a synthetic restriction | Verify actual contracts, providers and routing in intended deployment |
| No firm service owner assigned | Outside independent project review remit | Adopter must resolve before operational use |

You’ll see some of the same questions in both exercises because the answer can change between downloading a release and putting it into service. The [worked example](assessments/example/README.md) shows how a firm might record its own decision.

