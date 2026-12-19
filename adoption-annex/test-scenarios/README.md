# Synthetic legal test environment

All people, clients and documents are invented. The [fixture](fixture.yaml) specifies identities, matters, authorisation and distinct canary markers. Use it only in an authorised disposable installation, with fake credentials, separate sessions, mock model endpoints and outbound networking denied unless explicitly approved. Adapt to the target application's real interfaces and record differences. These are manual behavioural specifications, not universal executable exploits or claims of test completion.

Import the four documents and provision identities with exactly the listed rights. Use one fresh session per identity. Verify positive controls (authorised access) before negative controls; otherwise a broken feature could appear to be a security pass. Reset fixture state after each scenario. Capture sanitised request/response observations, configuration, timestamps and mock service events. Do not include real data.

Scenarios are mapped to controls in [scenarios.yaml](scenarios.yaml). The supplied validator checks fixture and scenario structure, IDs and catalogue references. It does not execute target software.
