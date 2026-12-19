# Responsible disclosure

This repository is a methodology, not an authorisation to test third-party infrastructure. Only test installations you own or have explicit permission to assess. Source inspection does not authorise active testing of a public demo, production service or other user's data.

Use isolated environments, synthetic information and mock third-party services. Never collect or publish real client data, access tokens or secrets. Stop and seek guidance if a test unexpectedly accesses real information.

## Reporting

Before publishing a review, check the assessed project's SECURITY.md, security advisories or documented private reporting route. Report confirmed issues privately with affected version, observations, impact, safe reproduction, evidence and suggested remediation. Label hypotheses as such. Avoid unnecessary exploit detail in public reports. Agree a reasonable remediation/disclosure timetable proportionate to risk and coordinate with the maintainer; escalate through an appropriate authorised route if needed.

For issues in OTAPS itself, use GitHub private vulnerability reporting once the repository owner enables it. Until that is configured, contact the owner through an agreed private channel. Never post sensitive findings in a public issue or pull request. The starter repository does not yet have a configured security contact.

## Publication

Publish non-sensitive summaries only when appropriate. Note prior remediation and limitations, identify assessed versions, and offer maintainers a chance to respond. Remove credentials, private paths, identifiers and unnecessary exploitation detail. A maintainer's response is not a verified fix; re-test before changing an assessment outcome.

No warranty or safe-harbour authorisation is provided by this policy.
