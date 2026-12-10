# Firecracker & E2B AI Code Sandbox MicroVM Studio

> Isolate untrusted LLM-generated Python/Bash code inside hardware-virtualized KVM Firecracker microVMs with <125ms snapshot restore, jailer seccomp isolation, and zero-egress virtio-net firewalls.

- **Live Interactive Studio**: https://talaripradeep.info/tools/firecracker-e2b-sandbox/
- **Production Study Guide**: https://talaripradeep.info/tools/firecracker-e2b-sandbox/learn.html
- **Visual Flow Workspace**: https://talaripradeep.info/studios/flow/?studio=firecracker-e2b-sandbox
- **Portfolio Hub (360 Studios)**: https://talaripradeep.info/studios/

## Quickstart & Local Verification

```bash
git clone https://github.com/Pradeeptalari14/tp-firecracker-e2b-sandbox.git
cd tp-firecracker-e2b-sandbox
python3 -m pip install pytest
PYTHONPATH=. pytest -v
```

## Security & Governance
- 100% SHA-pinned GitHub Actions CI (`persist-credentials: false`, least-privilege `contents: read`, job timeouts)
- Dependabot alerts & automated security updates enabled
- Real-time telemetry & interactive sandbox available in the live studio above
