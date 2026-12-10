"""Firecracker MicroVM Isolation & Snapshot Restore Budget Calculator."""


def validate_microvm_policy(config: dict) -> list[str]:
    violations = []
    jailer = config.get("jailer", {})
    if jailer.get("uid", 0) == 0:
        violations.append("CRITICAL: jailer must run as non-root UID")
    if jailer.get("seccomp_level", 0) < 2:
        violations.append("HIGH: seccomp_level must be 2 (strict filter)")
    net = config.get("network-policy", {})
    if not net.get("metadata_imds_blocked"):
        violations.append("CRITICAL: 169.254.169.254 IMDS access must be blocked")
    return violations
