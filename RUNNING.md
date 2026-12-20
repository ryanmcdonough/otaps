# Technical instructions

The [reader's guide](GUIDE.md) works without installing software. These commands exercise the bundled fictional models. Use Python 3.11 or later from the repository root.

```sh
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell alternative
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/validate.py
python scripts/verify_pack.py
python -m unittest discover -s tests -v
python scripts/run_suite.py --reference conforming --output reference-results.json
python scripts/run_suite.py --reference faulty --output faulty-results.json
```

The first run demonstrates 20 executable cases. The deliberately faulty model contradicts 13 and returns 1. Nine manual cases remain untested in both runs. Exit code 0 means at least one executable case ran and none contradicted the expectations or remained inconclusive. Code 1 indicates a contradiction or inconclusive execution. A selection containing only manual cases exits 2. Check the actual results for coverage, especially in CI.

## Reviewing development history

You can use the [collector and comparison instructions](COLLECTING.md) separately from the test suite. There’s a [fictional review](reviews/history-example.md) and a [snapshot](reviews/history-example.json) for trying the history skill without a GitHub connection. History is optional. Record the result under maintenance and keep raw snapshots outside the public report.

Check a local or GitHub snapshot against the [history schema](schemas/history.schema.json) with `python scripts/validate.py --history reviews/history-example.json`, substituting your file for the example. This checks structure. Verify the events and conclusions against the original records. Comparison output is a separate summary.

## Choose a profile

The default runs the whole catalogue. The optional profile flags can be combined.

```sh
python scripts/run_suite.py --reference conforming --profile legal
python scripts/run_suite.py --reference conforming --profile governance --profile cross-service
python scripts/run_suite.py --reference conforming --case GS-AUT-002
```

## Reviewing an actual release

Use the [adapter guide](assurance-suite/adapters/README.md) with an authorised installation. Keep local evidence under an ignored directory such as local-assessments/. Use the exact target format PROJECT@VERSION, where VERSION is the reviewed commit or release. The product adapter supplies observations and runs with your interpreter's permissions. Inspect it before use.

The [fictional report](reviews/reference/faulty-review.json) illustrates the structured companion to a plain-language review. Start with a new report and attach your own observations. For a report named report.json run the following command.

```sh
python scripts/validate.py local-assessments/report.json
```

- Set the profiles array to one or more of legal, governance and cross-service. Record each case in the selected profiles exactly once. Explain exclusions in the scope and mark individual irrelevant cases not_applicable with reasons. Use the four project observations to describe first use, decision consistency, tests and maintenance. These are qualitative judgements with cited bases. The validator checks their structure. A person checks whether the observations are fair.
- Set reference_model to false for a product. For an automated outcome use E3 and a local reference such as run.json#LA-MAT-001. The target, case, reference flag and outcome must match. A real product needs its own evidence.
- For a witnessed manual result use a record following [the manual schema](schemas/manual.schema.json) and a reference such as witnessed.json#LA-POL-005. Include the positive control, configuration, date, observation and limitations. Reserve E4 for verified behaviour in the intended environment.
- Other evidence such as inspected source notes can use a relative file path under the report folder. Include the original version and location in the note. For unknowns use E0 and an empty reference list.
- Keep the report and cited artefacts together. Checks compare supplied files and cannot authenticate the origin of a report, establish whether a witness is truthful, or detect coordinated alterations of both report and evidence. Review original observations separately.
- For the repository-wide command, use the naming convention *-review.json and *-run.json inside reviews/. Only put sanitised, publishable material there.

The legacy tests run separately from the adoption-annex directory with the same unittest command. The GitHub workflow includes both suites.

## Regenerate the optional plugin

Run `python scripts/build_plugin.py` from the framework root after changing the case catalogue, profile guide, templates or schemas. This refreshes the bundled references and creates a local ZIP in dist/. Run `python scripts/validate.py` to check the copies. Nothing is published by this command.
