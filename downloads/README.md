# Working with the review pack

If somebody’s asked for your view on a particular tool, read the overview and open the completed Board Papers example first. The first page is written for the person who asked the question. You can use just that page of the blank report if it’s all they need.

## Recording a fuller review

Make a private copy of the workbook. Start on Overview, give the version and the task, then pick the relevant questions. Leave unused rows blank. Use a single reference such as EV-01 for a source or a small bundle of related evidence. Add it to Evidence once, with enough detail for a colleague to find it again. Keep the underlying material in authorised storage.

The first five topic sheets record inspection judgements. Scenarios uses the six outcomes in the [method](../FRAMEWORK.md). The optional Controls tab is an index into the [adoption annex](../adoption-annex/FRAMEWORK.md), which has additional rules for the adopting firm. A workbook entry alone cannot establish compliance with those rules. The two sets of questions serve different purposes.

For a short exercise, select the few rows that matter by entering a result. For a full assessment, account for every case in each chosen profile. Use Not tested where a relevant case hasn’t been run and explain any exclusion. Check Summary for untouched rows and unresolved issues. A link check can tell you that a reference exists. Read the underlying evidence before relying on it. If a long note wraps beyond its row, use AutoFit Row Height. Use the fixed rows provided, with a second workbook for overflow. No macros or external data connections are required.

## Writing up

Carry the main consequence and the next step into the Word report. Include the evidence IDs, any changes in scope and a fair alternative explanation. When an observation is sensitive, keep the detail private and follow the [disclosure policy](../SECURITY.md). Store completed reports outside the source tree. No workbook data is automatically copied into Word or published.

The Word and Excel files are working documents. Use the [technical route](../RUNNING.md) for a schema-validated report. The plugin and the [history collector](../COLLECTING.md) are optional.

## Keeping editions aligned

Edit the method, catalogue, templates and adoption controls in their source folders first. The standalone Markdown guide and plugin copy the source material. The workbook includes case and control identifiers and titles from the YAML. The handbook and reports are edited for their readers. Review those examples when the source changes, especially the case protocol, test outcomes and [history example](../reviews/history-example.md). Run `python scripts/verify_pack.py` after updating the downloads. It checks the current release against the source files.

Written content and templates © 2026 Ryan McDonough and contributors, CC BY 4.0. Code and schemas use MIT. See the [licence terms](../LICENSE.md).
