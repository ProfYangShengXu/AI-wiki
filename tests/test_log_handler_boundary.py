"""MemoryLogHandler.get_recent 边界行为守护测试。

entries[-n:] 在 n=0 时等价于 entries[0:]（返回全部），
因此 n<=0 必须显式返回空列表，否则调用方拿不到预期的空结果。
"""

from bobanana.log_handler import MemoryLogHandler


def _handler_with(messages: list[str]) -> MemoryLogHandler:
    handler = MemoryLogHandler()
    for i, msg in enumerate(messages):
        handler.buffer.append({
            "time": f"t{i}",
            "level": "INFO",
            "module": "test",
            "message": msg,
        })
    return handler


def test_get_recent_zero_returns_empty():
    handler = _handler_with(["a", "b"])
    assert handler.get_recent(0) == []


def test_get_recent_negative_returns_empty():
    handler = _handler_with(["a", "b"])
    assert handler.get_recent(-1) == []


def test_get_recent_positive_returns_last_n():
    handler = _handler_with(["a", "b", "c"])
    result = handler.get_recent(2)
    assert [e["message"] for e in result] == ["b", "c"]
