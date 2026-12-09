# Design overview

The intended arrangement uses an Android phone as a small attended compute target:

**Windows → SSH → Termux → Ubuntu userspace → bounded job → JSON result**

The interesting part is not SSH. SSH already knows how to execute arbitrary commands.

The interesting part is refusing to turn an automation bridge into “remote shell, but with extra branding.”

This public slice therefore has three contracts:

- the caller chooses from a tiny job registry;
- the result must report the expected job and execution-location label;
- returned artifacts can be checked by digest before they are trusted.

The PowerShell entry point is intentionally boring: strict host-key checking, batch authentication, bounded connection settings, and hard failure when the remote side fails.

The public commands do not detect Android, enter Ubuntu, or attest to the physical device. The operator must configure SSH to open the intended environment. A `phone-ubuntu` string alone is not evidence of that setup.

`JobSpec.max_seconds` records intended budgets. The PowerShell example does not read those values or enforce a job deadline; connection/keepalive settings are a different limit. Result parsing and optional digest verification are separate Python calls, not automatic steps in the PowerShell script.
