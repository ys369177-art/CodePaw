from practice_03 import judge_case


# 正常執行且答案正確
assert judge_case({
        "stdout": "20\n",
        "stderr": "",
        "returncode": 0,
        "timed_out": False
    }, "20\n") == "AC"
# 正常執行但答案錯誤
assert judge_case({
        "stdout": "24\n",
        "stderr": "",
        "returncode": 0,
        "timed_out": False
    }, "20\n") == "WA"
# 答案正確但少一個換行
assert judge_case({
        "stdout": "20",
        "stderr": "",
        "returncode": 0,
        "timed_out": False
    }, "20\n") == "WA"
# 執行錯誤且沒有輸出
assert judge_case({
        "stdout": "",
        "stderr": "",
        "returncode": -1,
        "timed_out": False
    }, "20\n") == "RE"
# 答案正確但執行錯誤
assert judge_case({
        "stdout": "20\n",
        "stderr": "",
        "returncode": -1,
        "timed_out": False
    }, "20\n") == "RE"
# 執行逾時，returncode 為 None
assert judge_case({
        "stdout": "",
        "stderr": "",
        "returncode": None,
        "timed_out": True
    }, "20\n") == "TLE"

print("All tests passed!")