# Security boundary

This public repo ships no SSH private key, password, device address, host fingerprint, router configuration, or live remote-access secret.

Keep host identity verification strict. Keep the job registry small. Do not replace named jobs with arbitrary command passthrough.

Reject results that do not report the expected job, location label, and success value. A matching `execution_location` string is self-reported and is not hardware attestation. Trust in the physical host and Ubuntu environment must come from how the operator configures and verifies that environment.

The Python result-size limit does not bound the PowerShell script's raw stdout collection. `JobSpec.max_seconds` is metadata; the script does not enforce a wall-clock job timeout.
