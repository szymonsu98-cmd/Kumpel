from __future__ import annotations

import argparse

from kumpel.audit import AuditLog
from kumpel.learning import ImprovementLoop, Proposal
from kumpel.memory import Memory


def main() -> None:
    parser = argparse.ArgumentParser(description="Kumpel — safe self-improvement companion")
    parser.add_argument("action", choices=["status", "remember", "propose"])
    parser.add_argument("value", nargs="?")
    parser.add_argument("--source", default="user")
    args = parser.parse_args()

    memory = Memory()
    audit = AuditLog()
    loop = ImprovementLoop(audit)

    if args.action == "status":
        print({"memory_entries": len(memory.read()), "audit_log": str(audit.path), "version": "0.1.0"})
    elif args.action == "remember":
        if not args.value:
            parser.error("remember requires a lesson")
        memory.remember(args.value, args.source)
        audit.record("memory_added", {"source": args.source})
        print("Lesson saved")
    elif args.action == "propose":
        if not args.value:
            parser.error("propose requires a name")
        proposal_id = loop.propose(
            Proposal(args.value, "User requested an improvement proposal", "To be measured")
        )
        print(f"Proposal recorded: {proposal_id}")


if __name__ == "__main__":
    main()
