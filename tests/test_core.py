from kumpel.audit import AuditLog
from kumpel.memory import Memory


def test_memory(tmp_path):
    memory = Memory(str(tmp_path / "lessons.jsonl"))
    memory.remember("Test lesson", "test")
    assert memory.read()[0]["lesson"] == "Test lesson"


def test_audit_record(tmp_path):
    audit = AuditLog(str(tmp_path / "audit.jsonl"))
    record_id = audit.record("test", {"ok": True})
    assert len(record_id) == 16
