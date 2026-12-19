# Open Technology Assurance for Professional Services

**OTAPS supporting annex · Legacy v0.1.0 catalogue**

Use the [current review guide](../GUIDE.md) for a new assessment. This annex preserves the original eight-domain approach and legal examples for adopters.

A practical, evidence-based method for determining whether open-source software is suitable for a specific legal workflow and deployment. Source availability is an opportunity to establish trust, not a substitute for verification.

Start with [the introductory article](article/the-source-code-is-available.md), then read [the framework](FRAMEWORK.md). This is an independent draft, not a certification, penetration test or employer endorsement.

Read [the two-part review model](REVIEW-MODEL.md) to distinguish independent project evidence from organisation-specific adoption governance.

## Start an assessment

1. Define the intended workflow, information, deployment, identities and ownership using [the assessment template](templates/assessment.md).
2. Select relevant controls in [the catalogue](controls/README.md), recording applicability and required evidence.
3. Examine a pinned source version, then deploy it in an authorised, isolated environment with synthetic information.
4. Execute suitable [synthetic test scenarios](test-scenarios/README.md), capture evidence and record findings using [the finding template](templates/finding.md).
5. Determine use-case suitability. A failed or unverified mandatory control is not offset by successes elsewhere.
6. Engage maintainers privately where needed, review the decision with accountable owners and schedule reassessment.

## Repository map

| Path | Purpose |
|---|---|
| article/ | Introductory long-form essay |
| FRAMEWORK.md | Principles, assessment stages, decision rules and definitions |
| controls/ | Machine-readable control catalogue, eight domains |
| schemas/ | JSON Schema 2020-12 contracts for YAML documents |
| templates/ | Assessment, finding, threat model and maintainer response |
| test-scenarios/ | Synthetic fixture and manual, adaptable behavioural tests |
| assessments/example/ | Fictional worked example; never a real product assessment |
| scripts/ | Offline catalogue, schema and cross-reference validation |
| tests/ | Positive and negative validator tests |

## Validate locally

Requires Python 3.11+ and the packages pinned in requirements.txt. No live targets are contacted.

```sh
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell alternative: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/validate.py
python -m unittest discover -s tests -v
```

The root GitHub workflow includes this annex. Validation confirms structure and consistency, not that any product is safe or that synthetic tests have been executed. Review [security reporting](SECURITY.md), [governance](GOVERNANCE.md) and [contributing](CONTRIBUTING.md) before publishing.

## Licence

Documentation and data are CC BY 4.0; code and tooling are MIT. See [licensing](LICENSE.md).
