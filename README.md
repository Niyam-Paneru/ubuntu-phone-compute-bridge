# Ubuntu Phone Compute Bridge

My phone has a job now. It still makes me set my own alarm.

I wanted my Windows laptop to borrow the processor in my Android phone. A PowerShell script sends a named job to Ubuntu over SSH. Python checks the result and compares returned bytes with a trusted SHA-256 digest.

**[Read the project story](https://niyampaneru.me/case-study-niyam-lab.html)** · [Try it without a phone](RUN.md#try-the-contract-without-a-phone)

## What happens if the result changes?

From the `src` directory, run `python -m compute_bridge.demo` with Python 3.10 or newer.

```text
Sample job: health (ok=True)
Original bytes: match
Changed bytes: mismatch
```

The [local example](src/compute_bridge/demo.py) uses synthetic data. It shows the integrity check. A reported location alone cannot prove which device ran the job.

## Run a job on a phone

The [PowerShell controller](windows/Invoke-SafeUbuntuJob.ps1) accepts four names. It checks the SSH host key and returns the remote output. You supply the Ubuntu environment and credentials.

[Set up the controller](RUN.md#for-an-actual-remote-job) · [Supported jobs](docs/job-contract.md) · [Verification limits](docs/verification.md)
