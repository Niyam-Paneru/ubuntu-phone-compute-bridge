# Ubuntu Phone Compute Bridge

My phone has a job now. It still makes me set my own alarm.

A Windows PowerShell controller sends a named job over SSH to Ubuntu on a phone. A Python library reads the result and checks returned bytes against an expected digest.

**[Try the sample without a phone](RUN.md#try-the-contract-without-a-phone)** · [See the supported jobs](docs/job-contract.md)

The local example checks an intact result and then changes its contents. The first matches, the second fails. To run an actual phone job, [set up the SSH controller](RUN.md#for-an-actual-remote-job).
