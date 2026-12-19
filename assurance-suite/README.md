# OTAPS assurance scenarios

If you’d like to see what the tests actually pick up, I’d start with the example we’ve deliberately got wrong. There’s a fair bit more to be learnt from seeing which mistakes the tests catch and which questions remain open than there is from watching everything pass.

The [profile guide](../profiles/README.md) covers 21 legal cases, six corporate and governance cases and two cross-service cases. You can run 20 through the supplied software, whereas the other nine need somebody to observe the workflow and record what happened.

## Trying the supplied examples

From the repository root, follow the [setup instructions](../RUNNING.md) and run the two commands below. The first deliberately returns a failure status, so run each command separately.

```sh
python scripts/run_suite.py --reference faulty
python scripts/run_suite.py --reference conforming
```

Both examples use the same [fictional firm](fixtures/firm.yaml) and [case catalogue](cases/cases.yaml), with a fresh copy of the records for each automated case. The runner leaves the manual cases marked `not_tested` in both runs. Follow the individual protocols to record what worked, what didn’t and where you couldn’t get a reliable observation.

## Using the scenarios with a product

For an installation you’re authorised to test, you’ll need an [adapter](adapters/README.md) to translate what the product actually does into the observations the runner expects. Use an isolated environment with fictional credentials, separate identities, mock providers and outbound traffic disabled.

I’d keep a copy of the sanitised responses alongside the version, configuration and interfaces you checked, as you’ll want to be able to go back and see how the adapter arrived at its answer. The runner can tell you whether the value it received matched the one it expected, but it has no way of knowing whether the adapter faithfully represented the product’s response or missed an entire route through the application.

## Interpreting a result

Describe the behaviour you observed on each route, including any gaps in coverage. A successful demonstration of deletion in the supplied example tells you very little about retention periods, backups or legal holds in your own installation, all of which need checking against the way you intend to use it. The same applies to the audit trail and the accuracy you need from an AI-generated answer.

