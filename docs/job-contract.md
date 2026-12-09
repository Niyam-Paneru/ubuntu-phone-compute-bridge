# Job contract

A remote job is accepted only when the controller and worker agree on the same small contract.

## Request

- reviewed job name;
- no arbitrary command text;
- caller knows the expected worker location.

## Result

- `job` matches the requested name;
- `execution_location` matches the phone Ubuntu environment;
- `ok` is explicitly true;
- artifacts, when present, can be checked by digest.

The location is self-reported. Matching it establishes consistency with this contract, not physical-device identity or independent proof of execution. The caller must trust the configured SSH host and its execution environment. A matching digest establishes byte identity only when the expected digest comes from a trusted source.

The Python parser limits a UTF-8 result to 64 KiB by default. The PowerShell script returns raw stdout and does not apply that parser or limit itself. The registry's `max_seconds` field is informational; this public controller does not enforce a per-job runtime deadline.

## Failure rule

Connection failure, wrong job identity, wrong execution location, or failed integrity verification stays a failure.

There is intentionally no “helpful” fallback that runs the work somewhere else and returns a plausible-looking answer.
