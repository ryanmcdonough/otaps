# Governance

OTAPS is an independent working draft. No employer endorsement or certification body is represented.

## Stewardship

The initial repository owner maintains release integrity until additional maintainers are appointed. Proposed future governance: at least two reviewers for changes to blockers, evidence rules, security policy or licensing, with legal and security specialists consulted where relevant. Record conflicts of interest, sponsorship or relationships with assessed projects.

## Change process

Submit an issue describing rationale, risks, affected controls and compatibility. Pull requests must include fixture/schema changes and validation when relevant. Retain existing control IDs; deprecate rather than reuse IDs. Record breaking schema/control changes and migration guidance in CHANGELOG.md. A disputed finding is reviewed against evidence, not popularity or vendor status.

Versioning follows semantic versioning, with v0.x reserved for iteration. Pin each assessment to the framework version used. Review decisions remain historical; do not silently overwrite evidence.

## Release and accountability

A release should pass validation and tests, include reviewed release notes and identify unresolved issues. The initial owner must configure branch protection, required reviews and private disclosure settings before public launch. No CI workflow grants itself publication or deployment authority. Decisions to adopt a project belong to organisations using the framework, not the maintainers.
