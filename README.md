# Ubuntu Phone Compute Bridge

A Windows PowerShell controller can send a named job over SSH to an Ubuntu environment on a phone. A separate Python library checks the result. Otherwise the laptop can do the work and put the phone’s name on it. Group projects have enough of that already.

## Try the contract without a phone

With Git and Python 3.10+, run the local example. It uses only the standard library.

```sh
git clone https://github.com/Niyam-Paneru/ubuntu-phone-compute-bridge.git
cd ubuntu-phone-compute-bridge/src
python -m compute_bridge.demo
```

The demo parses a synthetic health response and checks two byte strings against the same expected digest. Everything runs on the computer where you start Python.

```text
Sample job: health (ok=True)
Original bytes: match
Changed bytes: mismatch
```

[Read the local example](src/compute_bridge/demo.py) · [See the job contract](docs/job-contract.md)

## For an actual remote job

The [PowerShell controller](windows/Invoke-SafeUbuntuJob.ps1) requires a configured SSH host that already opens the intended Ubuntu environment. It accepts four reviewed names: `health`, `python-smoke`, `benchmark` and `setup`. The last one checks for Python. It installs nothing.

The controller returns stdout after SSH succeeds. The caller runs the [result parser](src/compute_bridge/results.py) and checks any returned bytes against a trusted digest. A location field is self-reported. The local demo cannot establish which hardware ran a remote command. Registry time budgets are descriptive and do not enforce execution deadlines.

[Job registry](src/compute_bridge/jobs.py) · [Artifact verification](src/compute_bridge/integrity.py) · [Tests and scope](docs/verification.md)
