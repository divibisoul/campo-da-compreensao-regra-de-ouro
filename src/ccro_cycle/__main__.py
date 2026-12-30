"""Preserve the existing engine entry point and expose read-only ledger recovery."""
import sys


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--recover-genealogical-review":
        import argparse
        import json
        from pathlib import Path
        from .genealogy_graph import recover_genealogical_review_state

        parser = argparse.ArgumentParser(description="Recover a complete genealogical review state from its ledger")
        parser.add_argument("--ledger", type=Path, required=True)
        parser.add_argument("--expected-head", required=True)
        parser.add_argument("--repository-root", type=Path, required=True)
        parser.add_argument("--plan-evidence-dir", type=Path, required=True)
        args = parser.parse_args(sys.argv[2:])
        try:
            restored = recover_genealogical_review_state(
                args.ledger, expected_head_sha256=args.expected_head,
                repository_root=args.repository_root, plan_evidence_dir=args.plan_evidence_dir)
        except (ValueError, KeyError, OSError, TypeError) as exc:
            parser.exit(2, f"Recovery blocked: {exc}\n")
        print(json.dumps(restored, ensure_ascii=False, sort_keys=True))
        return 0
    from .engine_v2 import main as engine_main
    return engine_main()


if __name__ == "__main__":
    raise SystemExit(main())
