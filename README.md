Shared composite GitHub Actions
===============================

Contains reusable and public GitHub Actions focused on performance.
This is the action release branch.

Use as follows:

```
on: workflow_call
jobs:
  checks:
    runs-on: [self-hosted, v1]

    steps:
    - uses: analogdevicesinc/shared-actions/checkout@main
```
