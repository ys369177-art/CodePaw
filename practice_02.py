import subprocess
import sys
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CONFIG_DIR = BASE_DIR / "configs"

TEMP_PATH = BASE_DIR / "test_timeout.py"

while True:
    problem_id = input("請輸入題號：")
    config_path = CONFIG_DIR / f"{problem_id}.json"
    if config_path.is_file():
        break
    print(f"找不到題號 {problem_id} 的設定檔，請確認題號。")

with open(config_path, "r", encoding="utf-8") as f:
    problem = json.load(f)

ANS_PATH = BASE_DIR / problem["reference"]

# 用字典紀錄結果
judge = {}

# M2
for case in problem['cases']:
    case_id = case['id']
    expected = case['expected_stdout']
    try:
        result = subprocess.run(
            [sys.executable, TEMP_PATH],
            input=case['stdin'],
            capture_output=True,
            text=True,
            timeout=2
        )
    except subprocess.TimeoutExpired:
        print(f"===== Case: {case_id} =====")
        print("執行時間過長！")
        judge[case_id] = "TLE"
        continue
    actual = result.stdout
    rc = result.returncode
    print(f"===== Case: {case_id} =====")
    print(f"Input: {case['stdin']!r}")
    print(f"Expected: {expected!r}")
    print(f"Actual: {actual!r}")
    print(f"Return Code: {rc}")
    print()

    if rc != 0:
        judge[case_id] = "RE"
    elif actual == expected:
        judge[case_id] = "AC"
    else:
        judge[case_id] = "WA"


# M3
print("===== Judge Summary =====")
ac = 0
for case_id, state in judge.items():
    print(f"{case_id:10}{state}")
    if state == "AC":
        ac += 1
print()
print(f"Passed: {ac} / {len(judge)}")