# Verification

These checks exercise the local Python implementation. They require Python 3.10+ and only its standard library.

## Local checks

```bash
python -m compileall -q src
PYTHONPATH=src python -m unittest discover -s tests -v
```

Windows PowerShell:

```powershell
python -m compileall -q src
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

Expected evidence:

- source compilation exits successfully;
- the unittest suite passes the allowlist, structured-result identity/location, remote-failure, result-size, SHA-256, and tamper-detection checks.

## CI

CircleCI repeats source compilation and unittest discovery, then checks that the public proof/supporting files are present.

These checks validate the public protocol implementation. They do not execute the PowerShell controller, test SSH, establish that a live phone endpoint exists, or verify physical-device execution. The parser validates a reported location label, not hardware identity. No per-job timeout is enforced by the public PowerShell script.
