# Can I trust an assessment produced with OSLTA v0.2?

*Internal retrospective on the saved v0.2.0 ZIP, 19 December 2026. The framework authoring assistant also performed this review. This is a worked example using the earlier release and synthetic data. No independent user study took place.*

One of the advantages of trying a review guide out on your own software is that you can get hold of the person responsible for some of the more questionable decisions fairly quickly.

## The first five minutes

For this exercise I imagined a colleague in legal operations had asked me to help them decide whether to try a document review tool. The README pointed me to some useful examples and made it reasonably clear which decisions the firm would still need to take, whereas the first thing the quick start instructions asked me to do was set up a Python environment.

My imaginary colleague wanted to know where to start with a client’s restrictions on the use of AI. They could have made a decent start on that with a browser and a blank page. I’d want to sit down with an actual user before drawing any conclusions about where they’d get stuck, but I was fairly comfortable moving the installation instructions further down the page.

## Following a promise

Suppose a client changes their instructions on a Friday afternoon and there’s a bundle of documents sitting in a queue waiting to be processed. I’d be interested in what happens to that particular bundle, which was one of the things v0.2 suggested its policy change test covered.

Looking at LA-POL-003 in `legal-suite/cases/cases.yaml`, the first job finished before the policy changed and the second was submitted afterwards. The result told me something useful about subsequent submissions, whilst leaving the question about Friday’s bundle entirely open. We needed a separate exercise in which a job was still waiting when the instruction changed.

## Would the tests notice a wrong answer?

All ten core tests and eleven annex tests passed. When I changed the fictional application’s response to £125 against an expected £125,000, LA-OUT-001 came back as inconclusive because I’d made getting the amount right a prerequisite for testing whether we could get the amount right.

I also tried changing a result in a temporary copy of `reviews/reference/faulty-review.json` from `contradicted` to `demonstrated`. The validator in `scripts/validate.py` was quite happy with that, and equally happy when I gave it a reference to a file that didn’t exist. We’d gone to the trouble of comparing the expected result with what happened during the test, then accepted the presence of a reference in the report without following it back to the observation.

## What another maintainer could pick up

I’d keep the deliberately faulty example. Somebody picking up the project could reproduce eight contradictions across five areas and see the expected results without needing a hosted account. The ZIP couldn’t tell me how the maintainers had responded to issues or who else could put out a release, so I’d leave those questions open.

The observations above relate to v0.2. If you’re looking at a later release, the [change history](../CHANGELOG.md) is a useful starting point for deciding which of these exercises to repeat.

