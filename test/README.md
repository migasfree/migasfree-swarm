# Test Environments

This directory contains containerized Migasfree client environments and load-testing tools:

* **`client4/`**: Ubuntu Focal (Migasfree client v4) test image.
* **`client5/`**: Ubuntu Jammy (Migasfree client v5) test image.
* **`client5-arch/`**: Arch Linux (Migasfree client v5) test image.
* **`client5-oracle/`**: Oracle Linux 8 (Migasfree client v5) test image.
* **`lib_client.sh`**: Shared helper used by the client `run.sh` scripts when executed inside a `migasfree-swarm` host.
* **`stress_sync.py`**: Ramp-up synchronization stress test using Docker client containers (`client5/`).

For instructions on running `stress_sync.py` (including from a separate load-generator host), see **[Sync Stress Testing](../doc/how-to/stress-testing.md)**.
