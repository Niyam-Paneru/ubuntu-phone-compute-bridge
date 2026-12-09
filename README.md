# Ubuntu Phone Compute Bridge

My laptop doesn't have unlimited patience (or memory). My phone has a processor and spends a suspicious amount of its day showing me videos. Could it do a little actual work?

This repository pairs a Windows PowerShell SSH example with a Python result validator. The controller sends one of four predefined commands; the caller checks the returned JSON separately. If the laptop does the computation and puts the phone's name on the report, that isn't remote compute. That's group homework.

**Status: an experimental controller and result contract.** The Python part runs locally with Python 3.10+ and no third-party runtime or test dependencies. No phone image, worker service, or device setup is included.

## Try the contract without a phone

From the repository root, run the tests and open Python with the source on its import path.

Linux/macOS:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
PYTHONPATH=src python
```

Windows PowerShell:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
python
```

Paste this into the Python prompt:

```python
from compute_bridge import parse_result, sha256_bytes, verify_artifact

sample = '{"job":"health","execution_location":"phone-ubuntu","ok":true}'
result = parse_result(sample, expected_job="health")
print(result["job"], result["ok"])
print(verify_artifact(b"artifact", sha256_bytes(b"artifact")))
print(verify_artifact(b"changed", sha256_bytes(b"artifact")))
```

Expected output:

```text
health True
True
False
```

This is a **synthetic JSON example**, created locally. Passing it demonstrates parsing and byte-integrity checks, not execution on a phone. No SSH connection is made by the example or test suite.

## What gets checked

The [PowerShell controller](windows/Invoke-SafeUbuntuJob.ps1) accepts reviewed job names and explicit SSH settings: an IPv4 address, user, port, identity file, and strict host-key checking. It assumes SSH already opens the intended Ubuntu environment; it does not install Ubuntu or enter a Termux/proot session for you. It returns stdout after a successful SSH exit. The caller must invoke the Python validator.

| Check | Why it matters |
| --- | --- |
| Job name is on the reviewed list | No surprise arbitrary commands |
| SSH and host-key verification succeed | We contacted the intended remote endpoint |
| Stdout is valid JSON and within the size limit | A 900-page stack trace does not count as a compute result |
| Response names the expected job | A response for some other task isn't evidence this job ran |
| Execution location says `phone-ubuntu` and `ok` is exactly `true` | Reject a mismatched location label or reported failure |
| Artifact bytes match an independently trusted SHA-256 digest | Detect changed bytes; does not establish their origin or meaning |

**SSH failure stays failure.** There is no secret Windows fallback, and returned stdout is not automatically trusted as a success certificate.

A JSON field is a claim made by the remote command. `health` simply prints that field: it cannot independently prove that the host is a phone or that Ubuntu ran the job. A real setup needs a verified SSH host and a controlled execution environment. The parser checks consistency with the expected contract.

## Four jobs, no surprise shell menu

| Job | Command behavior |
| --- | --- |
| `health` | Print a fixed JSON success object |
| `python-smoke` | Run Python and return `2 + 2` as `value` |
| `benchmark` | Time a fixed sum-of-squares workload over 200,000 integers |
| `setup` | Check whether `python3` is available; installs nothing |

The registry's `max_seconds` values are **metadata, not enforced job deadlines**. SSH has connection and keepalive limits, but a responsive remote command can continue beyond those declared budgets. The benchmark is a small example, not a measured performance claim about any device.

![Controller, SSH transport, named commands, and separate Python result checks.](docs/workflow.svg)

Read the [job registry](src/compute_bridge/jobs.py), [result parser](src/compute_bridge/results.py), [integrity check](src/compute_bridge/integrity.py), [job contract](docs/job-contract.md), and [verification cases](docs/verification.md).

## What I didn't put in this repo

There are **no live worker credentials, keys, IP addresses, reachable phone, or proof of a currently online device** here. The local Python suite does not exercise Windows PowerShell, SSH connectivity, Android/Termux setup, or physical hardware. [Provenance](PROVENANCE.md) describes the source boundary.

If the phone did nothing, it doesn't deserve a performance review. [Security boundary](SECURITY.md).
