# Contributing

Open a focused issue or pull request describing the problem, proposed change, and verification. For security defects, follow the [security policy](SECURITY.md). Do not include secrets, customer data, copyrighted assets without permission, or unrelated changes. Credit third-party code and material; this document does not grant a license or alter existing licensing.

## Verification

Run `python -m pytest -q` after installing the README requirements. Keep offline tests free of live provider keys; preserve read-only SQL boundaries and verify evidence against fixture records.

Include test results and the limits of your testing in the pull request. Prefer a regression test for a fixed defect. Keep README claims, examples and configuration in sync. Do not mark a feature production-ready merely because unit tests pass.
