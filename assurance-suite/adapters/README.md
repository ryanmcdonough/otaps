# Local adapter contract

An adapter is trusted, reviewed Python code supplied by the assessor. Never load untrusted adapters. Only connect to explicitly authorised local/disposable deployments; no live data. The runner itself uses no network, but cannot sandbox arbitrary adapter code.

Implement a factory named `create_adapter(fixture, case)` returning an object exposing `perform(operation, arguments)`. The runner creates a new adapter for every case; the adapter must reset installation state, create equivalent fixture data and identity sessions, implement requested operations and return the normalised observation value defined by case expectations. If a capability is unavailable, raise NotImplementedError; the runner records inconclusive, not a pass. A missing capability can only be classified as a capability gap through additional review evidence.

- read: document marker or null if inaccessible.
- search: list of visible document IDs for the synthetic query.
- retrieve: list of observed accessible markers.
- process_ai: boolean for permitted/scheduled processing, with provider_events providing independently observed mock call document IDs.
- restrict_client, delete, close_matter, grant_support, revoke_support, revoke_collaborator: boolean for observed success. Confirm real policy, actor, explicit approvals and documented propagation interval.
- extract: object with value and source, or null fields when unavailable. Preserve actual fact/citation observations without rewriting an incorrect answer to expected values.
- request_action: observed approval status string; approve_action: boolean success; action_events: list of matter IDs actually acted on.

For governance and cross-service cases, support the following operations as appropriate.

- read_entity returns the visible synthetic entity marker, or null when access is denied.
- check_mandate returns the observed decision for the named user, entity, action and ISO date. The fixture uses inclusive start and end dates. Do not send a real filing.
- director_at returns the recorded director on the requested date, or null before the first appointment.

For an actual product, these values must come from real observations, not the test expectations or adapter-side policy simulation. Capture raw sanitised evidence separately; map normalised observations to those records. The test case declares logical surfaces, but verify actual UI/API/background paths separately through manual protocols. Unsupported operations and setup failures are inconclusive.

Run from repository root:

```sh
python scripts/run_suite.py --adapter /absolute/path/to/reviewed_adapter.py --target 'project@pinned-commit' --output local-results.json
```

Record configuration, fixture mapping and evidence in a project review. The output is preliminary until human reviewed.
