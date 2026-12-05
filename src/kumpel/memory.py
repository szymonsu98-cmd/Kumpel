from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass(frozen=True)
class MemoryEntry:
    lesson: str
    source: str
    created_at: str


class Memory:
    """Append-only local memory. Sensitive data is intentionally excluded."""

    def __init__(self, path: str = "memory/lessons.jsonl") -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def remember(self, lesson: str, source: str) -> None:
        lesson = lesson.strip()
        if not lesson:
            raise ValueError("lesson cannot be empty")
        entry = MemoryEntry(
            lesson=lesson,
            source=source,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(asdict(entry), ensure_ascii=False) + "\n")

    def read(self) -> list[dict]:
        if not self.path.exists():
            return []
        entries = []
        with self.path.open("r", encoding="utf-8") as handle:
            for line in handle:
                if line.strip():
                    entries.append(json.loads(line))
        return entries
