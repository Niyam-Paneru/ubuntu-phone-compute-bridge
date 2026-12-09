"""Check a sample result and a changed artifact, entirely on this machine."""

from . import parse_result, sha256_bytes, verify_artifact


def main() -> None:
    sample = '{"job":"health","execution_location":"phone-ubuntu","ok":true}'
    result = parse_result(sample, expected_job="health")
    print(f"Sample job: {result['job']} (ok={result['ok']})")

    expected_hash = sha256_bytes(b"original sample")
    for label, received in [
        ("Original bytes", b"original sample"),
        ("Changed bytes", b"edited sample"),
    ]:
        matches = verify_artifact(received, expected_hash)
        print(f"{label}: {'match' if matches else 'mismatch'}")


if __name__ == "__main__":
    main()
