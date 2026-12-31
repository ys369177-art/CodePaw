from practice_03 import judge_case


# 正常執行且答案正確
def test_correct_answer():
    # Arrange: 準備測試資料
    result = {
            "stdout": "20\n",
            "stderr": "",
            "returncode": 0,
            "timed_out": False
        }
    expected = "20\n"

    # Act: 執行待測功能
    status = judge_case(result, expected)

    # Assert: 驗證執行結果
    assert status == "AC"


# 正常執行但答案錯誤
def test_wrong_answer():
    result = {
            "stdout": "24\n",
            "stderr": "",
            "returncode": 0,
            "timed_out": False
        }
    expected = "20\n"

    status = judge_case(result, expected)

    assert status == "WA"

# 答案正確但少一個換行
def test_missing_newline():
    result = {
            "stdout": "20",
            "stderr": "",
            "returncode": 0,
            "timed_out": False
        }
    expected = "20\n"

    status = judge_case(result, expected)

    assert status == "WA"

# 執行錯誤且沒有輸出
def test_runtime_error():
    result = {
            "stdout": "",
            "stderr": "",
            "returncode": -1,
            "timed_out": False
        }
    expected = "20\n"

    status = judge_case(result, expected)

    assert status == "RE"

# 答案正確但執行錯誤
def test_runtime_error_with_correct_output():
    result = {
            "stdout": "20\n",
            "stderr": "",
            "returncode": -1,
            "timed_out": False
        }
    expected = "20\n"

    status = judge_case(result, expected)

    assert status == "RE"
    
# 執行逾時，returncode 為 None
def test_timeout():
    result = {
            "stdout": "",
            "stderr": "",
            "returncode": None,
            "timed_out": True
        }
    expected = "20\n"

    status = judge_case(result, expected)

    assert status == "TLE"
