import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
# 取當前檔案的絕對路徑，再取上一層資料夾路徑
CONFIG_DIR = BASE_DIR / "configs"

while True:
    pid = input("請輸入題號：")
    config_path = CONFIG_DIR / f"{pid}.json"
    if config_path.is_file():
        break
    print(f"找不到題號 {pid} 的設定檔，請確認題號。")

with open(config_path, "r", encoding="utf-8") as f:
    problem = json.load(f)

# print(type(problem))
# print(problem["title"])
# print(problem["cases"])

print(f"題號：{problem['id']}")
print(f"題目名稱：{problem['title']}")
print(f"測資數量：{len(problem['cases'])}")
print(f"參考答案：{problem['reference']}")


for case in problem['cases']:
    print(f"Case: {case['id']}")
    print(f"Input: {repr(case['stdin'])}")
    print(f"Expected: {repr(case['expected_stdout'])}")
    
files = problem["compare"]["files"]

if files:
    print("需要比較檔案：是")
    print(f"檔案名稱：{', '.join(files)}")
else:
    print("需要比較檔案：否")

