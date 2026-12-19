# Open Technology Assurance for Professional Services

OTAPS · Supporting adoption catalogue v0.1.0

## Purpose and limits

If you’re considering using a project within your own firm, start by describing the work you’d like somebody to be able to do and the information they’d need to do it. I’d expect a rather different conversation about a tool that reformats public guidance on a laptop from the one we’d have about the same tool processing a client’s documents as part of a shared service.

The [two-part review model](REVIEW-MODEL.md) explains how to make use of somebody else’s review and where you’ll need evidence of your own. The decision belongs to the adopting organisation and applies to the version, deployment, task and date you’ve recorded. It carries no wider certification of security, compliance, professional fitness or licence compatibility.

## Principles

A repository can tell you a great deal about how a project came together, particularly if you can follow a decision through to the code, the test and the release in which it appeared. I’d still want to see the behaviour that matters to our firm demonstrated in circumstances that reflect how we’d actually use it. The number of commits, the volume of documentation and the way the code was written tell us very little about whether we can do that.

Record any gaps in the evidence and give the maintainer a fair opportunity to explain or correct what you found. If you’ve had to write a particularly useful test to establish the answer for yourself, consider whether you could contribute a fictional version of it back to the project.

## Context and use classifications

Identify the repository and the precise release, tag or commit you reviewed, along with the date, deployment and any changes you’ve made. Describe the data, jurisdictions, integrations and people or services with access, including who would own the service and what you’ve excluded from the review.

| Class | Typical use |
|---|---|
| U0 | Isolated exploration using synthetic or approved public information |
| U1 | Approved, low-sensitivity internal utility |
| U2 | Confidential business or operational information |
| U3 | Client/matter information, potentially privileged material |
| U4 | Critical services, external access or consequential automated actions |

A publicly accessible service might fall into U4 without ever seeing a client document, whereas an internal U3 application could hold some of the most sensitive material in the firm. Select all the classes that describe the proposed use and explain any additions to, or exclusions from, the suggested controls. Even a U0 exercise still needs to respect permissions, keep secrets out of the test data and meet applicable obligations.

## Eight domains

| Domain | Objective | Example evidence |
|---|---|---|
| Functional suitability (FUN) | Useful, accurate workflows and failure handling | Workflow acceptance tests |
| Engineering maturity (ENG) | Understandable, reproducible, maintainable software | Independent build, architecture and test review |
| Security posture (SEC) | Protect information and functionality | Threat model, authorised access tests |
| Licensing and IP (LIC) | Rights compatible with intended use and modification | Licence inventory, qualified review |
| Project sustainability (SUS) | Understand upstream and dependency continuity | Release history, maintenance and exit plan |
| Legal-specific controls (LEG) | Protect confidentiality, matter boundaries and client terms | Synthetic ethical wall and lifecycle tests |
| Operational ownership (OPS) | Accountable, recoverable operation | Runbooks, restoration and upgrade exercises |
| AI assurance (AI) | Evaluate and govern model-enabled behaviour | Grounding, restrictions and adversarial evaluations |

The [control catalogue](controls/README.md) gives you a starting point for each area. If you’re leaving a control out, record why. For example, before deciding that the AI checks don’t apply, it’s worth establishing whether an optional integration is enabled or a background service is already processing documents on your behalf.

## Evidence and outcomes

| Level | Meaning |
|---|---|
| E0 | Unverified: no meaningful evidence |
| E1 | Asserted: documentation or maintainer statement |
| E2 | Inspected: direct source/configuration review |
| E3 | Tested: reproducible, controlled behaviour |
| E4 | Operationally verified: demonstrated in intended deployment |

You can have very good evidence that something doesn’t work. An E4 observation might establish beyond much doubt that a control has failed in your intended deployment, which is why there’s a separate outcome alongside the evidence level.

Use **satisfied**, **partially_satisfied**, **not_satisfied**, **not_verified** or **not_applicable**. A satisfied control needs at least the required level of evidence, which you can raise where the circumstances warrant it. Investigate conflicting observations and leave anything you couldn’t verify open. Include dates, methods, locations and limitations for the exact version and environment you examined, keeping client information and credentials out of public reports.

Assess likelihood and the consequences for the people and organisations involved. Use **critical** for unacceptable exposure, **high** for significant risk, **medium** for a material weakness, **low** for limited risk and **informational** where you’ve identified no material risk. A technical severity measure such as CVSS can help inform that judgement.

## Decision rules

Each control sets out the suggested usage classes, the minimum evidence and the classes for which a failure would prevent adoption. If a blocking control applies and you’ve only partially satisfied it, found it wanting or been unable to verify it, the proposed use remains blocked. You can revisit that decision once you’ve demonstrated and retested an effective remedy, including a compensating control, or documented a genuine change of scope which removes the requirement. A failed test in itself is no reason to mark something as inapplicable.

Any unresolved critical finding relevant to the intended use blocks adoption, however well the application performed elsewhere. The firm can add mandatory controls of its own, and accepting a risk cannot waive a mandatory contractual or legal requirement. For the remaining risks, record how they’ll be dealt with, who owns them and when they’ll be reviewed.

Choose the outcome that describes the decision you’re actually making.

- **Suitable:** required evidence obtained, no unresolved blockers, routine approvals remain.
- **Conditionally suitable:** specified non-blocking conditions and risk treatments must be completed or approved before adoption; no unresolved mandatory blocker.
- **Restricted to evaluation:** no permission for proposed operational use; only a separately scoped isolated evaluation may proceed.
- **Not suitable for proposed use:** material blockers prevent adoption.
- **Insufficient evidence:** material uncertainty prevents a positive decision.

Include the proposed classes, conditions, blockers and outstanding risks in the decision, together with the owners, reviewers and reassessment date. If all you’ve agreed to is an isolated evaluation, make that clear to the person who asked whether they could use the software on a live matter.

## Assessment lifecycle

1. **Discovery:** pin source and define deployment, workflow, information, jurisdiction and owners.
2. **Repository review:** trace architecture, licences, dependencies, release practices and maintainers.
3. **Automated analysis:** where appropriate run SAST, dependency and secrets scanners locally; validate results manually.
4. **Controlled deployment:** build within a disposable, isolated environment; deny outbound traffic by default, use mock integrations and synthetic data.
5. **Behavioural testing:** test actual interfaces, APIs, exports and background processing; observe fail-closed behaviour and record reproducible evidence.
6. **Findings and engagement:** record expected/observed behaviour, severity, context and remediation; disclose responsibly.
7. **Suitability decision:** engineering, security, legal/risk and operational owners review according to organisational authority.
8. **Continuous reassessment:** re-open after material releases, vulnerabilities, integration/model/configuration changes, scope changes or owner changes; schedule periodic reviews.

## Finding record

Use a stable ID, linked control(s), affected source version, actual and expected behaviour, evidence, reproducibility, safety/handling restrictions, consequences, severity, affected usage classes, remediation and ownership/status. Redact actionable vulnerability details until responsibly disclosed.

## Established references

These are reference points for further mapping, not verified equivalence or compliance claims. Obtain the current editions and applicable requirements before formal use.

- ISO/IEC 27001 and 27002 (information security), ISO/IEC 42001 (AI management), ISO/IEC 25010 (product quality)
- NIST SSDF and AI RMF
- OWASP ASVS and OWASP guidance for generative AI applications
- OpenSSF Scorecard and SLSA
- SPDX and CycloneDX

## Governance

Maintain stable control IDs; change via review, with versioned release notes and migration guidance. Invite legal engineers, maintainers, security practitioners, risk specialists and legal professionals to contribute. See [governance](GOVERNANCE.md).
