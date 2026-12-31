def normalize_text(text: str) -> str:
    return text.replace("\r\n", "\n")

def compare_text(
    expected: str,
    actual: str,
    normalize_newlines: bool = True
) -> bool:
    """比較兩段文字，依照設定決定是否統一換行格式。"""

    if normalize_newlines:
        actual = normalize_text(actual)
        expected = normalize_text(expected)
    
    return actual == expected

# 輔助函式: 協助產生完整判題結果
def make_result(
    status: str,
    *,
    reason: str | None = None,
    filename: str | None = None,
    expected_output: str | None = None,
    actual_output: str | None = None,
    stderr: str | None = None
) -> dict:
    """建立統一格式的判題結果。"""

    return {
        "status": status,
        "reason": reason,
        "filename": filename,
        "expected_output": expected_output,
        "actual_output": actual_output,
        "stderr": stderr
    }


def compare_results(
    reference: dict,
    submission: dict,
    rules: dict
) -> dict:
    """比較參考程式與學生程式的執行結果。"""
    
    # 確認正解程式碼是否逾時或異常結束
    if reference["returncode"] != 0 or reference["timed_out"]:
        return make_result(
            status="JE",
            reason="reference_error"
        )

    # 確認正解程式有產生所有必要檔案
    for filename in rules["files"]:
        if reference["files"].get(filename) is None:
            return make_result(
                status="JE",
                reason="reference_missing_file",
                filename=filename
            )

    # 判斷使用者程式碼是否逾時或異常結束
    if submission["timed_out"]:
        return make_result(
            status="TLS",
            reason="time_limit_exceeded"
        )
    if submission["returncode"] != 0:
        return make_result(
            status="RE",
            reason="runtime_error",
            stderr=submission["stderr"]
        )

    normalize = rules["normalize_newlines"]
    # 如果要求比較 stdout，就進行文字比對
    if rules["stdout"]:
        same = compare_text(
            expected=reference["stdout"], 
            actual=submission["stdout"],
            normalize_newlines=normalize)
        if not same:
            return make_result(
                status="WA",
                reason="stdout_mismatch",
                expected_output=reference["stdout"],
                actual_output=submission["stdout"]
            )

    # 檢查必要的輸出檔案是否存在、內容是否相同
    for filename in rules["files"]:
        expected = reference["files"].get(filename)
        actual = submission["files"].get(filename)
        if actual is None:  # 確認檔案內容是否為 None
            return make_result(
                status="WA",
                reason="missing_file",
                filename=filename
            )
        same = compare_text(
            expected=expected,
            actual=actual,
            normalize_newlines=normalize
        )
        if not same:
            return make_result(
                status="WA",
                reason="file_content_mismatch",
                filename=filename,
                expected_output=expected,
                actual_output=actual
            )

    return make_result("AC")