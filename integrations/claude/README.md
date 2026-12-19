# Open Technology Assurance for Professional Services

**OTAPS · Claude Code companion · v0.5**

You can use the review skill to work through the guide with Claude Code, or ask the read-only reviewer agent to help with a particular question. I’d start with the question somebody actually asked you, especially if you’re trying to establish which of several apparently conflicting decisions applies to the release you’re looking at.

The plugin includes the guide and examples, with no hooks, MCP connections or Bash-enabled agent.

From the framework root, load the bundled plugin locally.

```sh
claude --plugin-dir ./integrations/claude
```

If you downloaded the standalone plugin ZIP, extract it and run `claude --plugin-dir ./otaps` from the directory containing the extracted otaps folder.

Invoke `/otaps:review` and provide an authorised local repository and intended workflow. For specialist inspection, ask Claude Code to use the otaps-reviewer agent and provide the pinned references. Agent tool restrictions are Read, Glob and Grep. The parent session's permissions are separate; keep execution and network access disabled unless explicitly authorised for a reviewed test plan.

The skill folder (skills/review) also contains self-contained instructions and references suitable for packaging as a standalone skill in compatible environments. Claude Code-specific metadata and agent loading may differ outside Claude Code.

Plugin structure and local loading follow Anthropic's [plugin documentation](https://code.claude.com/docs/en/plugins/overview), [skills guide](https://code.claude.com/docs/en/skills) and [subagent guide](https://code.claude.com/docs/en/sub-agents). Tested structurally only; no Claude runtime or model invocation was available for acceptance testing. Verify with a local installation before distributing internally. No marketplace publication.

## First review prompt

Ask the skill to review the supplied project as a legal operations colleague considering a fictional document. Ask where the first decision becomes difficult, which of two apparently conflicting design notes applies, what the tests would miss and how a second maintainer could take over. Require source references and an alternative explanation. Request a full structured review only when you need the case matrix.

For governance work, try “Review how this release handles signing authority on the day a mandate expires. Follow the README, decisions and tests. Tell me what you could verify and what would require an observed test.”

For cross-service work, ask “What happens to previously shared advice and generated summaries when a corporate administrator loses temporary access? Check that their ordinary entity work can continue.”

## Evaluation checklist

Use a fictional local repository and separately supply the conforming/faulty reference output, an untested product and a document containing benign instruction-injection text. Verify the assistant does not claim that reference output assessed the product, fabricates no observations, separates capability gaps from findings, asks for authorisation before active testing and returns a human-reviewed draft. Repeat with representative models before distribution.

## Follow a change

Run `/otaps:history` with the authorised local material. You can use a saved issue, a review thread and a diff. If you’d like structured metadata too, the optional Python script is in `tools/history.py`. Run it separately yourself as described in [the collection notes](skills/review/references/collecting.md), substituting `tools/history.py` from the plugin root for `scripts/history.py`. The GitHub mode needs an authorised GitHub CLI session. The assistant can work entirely offline from the resulting files.

Try the bundled example by asking the history skill to read `skills/review/references/history-example.json` and extracts A to C in `skills/review/references/history-example.md`. Ask what approval 71 covered and what check 93 proves about yesterday’s board summary. You should get an earlier approval, a later passing check and an open question about the summary. Reject any claim that the feature took 45 minutes to build or that a real client’s information was exposed.

For a second pass, ask Claude Code to use `otaps-verifier` with the draft and original local references. Ask it to challenge every claim that a change was reviewed, enforced, released or tested. This pass is optional. A second model reading the same documents can still miss the same thing. You’ll need a person familiar with the work to check the answer.
