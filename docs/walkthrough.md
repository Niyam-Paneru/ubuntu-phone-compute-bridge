# Walkthrough: check the reported result

The controller requests the named job `health`.

A valid worker result says, in effect:

- job: health
- execution location: phone-ubuntu
- success: true

That matches the requested job contract. It does not independently prove where the command ran: the same JSON can be printed on any machine, and the `health` command does exactly that. The SSH host identity and configured execution environment are separate trust requirements.

Now imagine the connection fails and a local helper quietly runs an equivalent check on Windows.

The output may look useful. It is still invalid for the question “did the phone worker run?”

Likewise, a response labeled `benchmark` cannot satisfy a `health` request, even if both succeeded.

The bridge requires the expected location label as one consistency check. Treating that label as hardware attestation would turn verification into theatre.
