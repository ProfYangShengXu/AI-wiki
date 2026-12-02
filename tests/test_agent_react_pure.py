"""agent_react.py 纯函数测试 — 不触发 LLM / 网络。"""

from bobanana.agent_react import (
    SUMMARY_ARG_VALUE_MAX,
    SUMMARY_RESULT_MAX,
    _approx_tokens,
    _summarize_result,
    _summary_args,
)


class TestApproxTokens:
    """token 估算必须恒 >= 1, 避免预算计算里出现除零。"""

    def test_empty_text_returns_one(self):
        assert _approx_tokens("") == 1
        assert _approx_tokens(None) == 1

    def test_scales_with_length(self):
        assert _approx_tokens("a" * 40) > _approx_tokens("a" * 4)


class TestSummarizeHelpers:
    """摘要函数需截断到常量长度, 不得把整段工具结果塞进流式事件。"""

    def test_summary_args_truncates_long_value(self):
        out = _summary_args({"q": "x" * (SUMMARY_ARG_VALUE_MAX * 3)})
        assert out.endswith("...")
        assert len(out) <= SUMMARY_ARG_VALUE_MAX + len("q=") + 3

    def test_summary_args_handles_empty(self):
        assert _summary_args(None) == "-"

    def test_summarize_result_error_truncated(self):
        out = _summarize_result({"error": "e" * (SUMMARY_RESULT_MAX * 2)})
        assert len(out) == SUMMARY_RESULT_MAX

    def test_summarize_result_plain_text_truncated(self):
        out = _summarize_result("y" * (SUMMARY_RESULT_MAX * 2))
        assert len(out) == SUMMARY_RESULT_MAX
