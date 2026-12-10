import json, pathlib
from src.sandbox_policy import validate_microvm_policy


def test_default_firecracker_policy_is_hardened():
    cfg = json.loads(pathlib.Path("firecracker_vm.json").read_text())
    assert validate_microvm_policy(cfg) == []


def test_detects_root_jailer_violation():
    bad = {"jailer": {"uid": 0, "seccomp_level": 0}, "network-policy": {"metadata_imds_blocked": False}}
    assert len(validate_microvm_policy(bad)) == 3
