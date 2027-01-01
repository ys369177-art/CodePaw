from unittest.mock import Mock

# 1. 建立一個 Mock 物件
mock_runner = Mock()

# 2. 設定 side_effect
# 第一次回傳 {"stdout": "20\n", "returncode": 0}
# 第二次回傳 {"stdout": "25\n", "returncode": 0}
mock_runner.side_effect = [
    {"stdout": "20\n", "returncode": 0},
    {"stdout": "25\n", "returncode": 0}
]

# 3. 第一次呼叫
reference = mock_runner(
    "teacher.py",
    stdin="10\n",
    timeout=2
)

# 4. 第二次呼叫
submission = mock_runner(
    "student.py",
    stdin="10\n",
    timeout=2
)

# 5. 印出兩次取得的結果
print(reference)
print(submission)

# 6. 印出總呼叫次數
print(mock_runner.call_count)

# 7. 印出最後一次呼叫的參數
print(mock_runner.call_args)

# 8. 印出所有呼叫紀錄
print(mock_runner.call_args_list)