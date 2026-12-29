import subprocess
import sys
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
CONFIG_DIR = BASE_DIR / "configs"


def run_program(
    program_path: Path,
    stdin: str,
    timeout: float = 2.0
) -> dict:
    """執行指定的 Python 程式並回傳執行資訊。"""

    result_dict = {
        "stdout": "",
        "stderr": "",
        "returncode": None,
        "timed_out": False
    }
    try:
        result = subprocess.run(
            [sys.executable, program_path],
            input=stdin,
            capture_output=True,
            text=True,
            timeout=timeout
        )
    except subprocess.TimeoutExpired:
        result_dict['timed_out'] = True
        return result_dict
    
    result_dict["stdout"] = result.stdout
    result_dict["stderr"] = result.stderr
    result_dict["returncode"] = result.returncode

    return result_dict


def judge_case(
    result: dict,
    expected: str
) -> str:
    """根據執行結果與預期輸出判定單筆測資狀態。"""

    if result["timed_out"]:
        return "TLE"
    if result["returncode"] != 0:
        return "RE"
    if result["stdout"] == expected:
        return "AC"

    return "WA"




def main() -> None:
    # 輸入題號
    while True:
        problem_id = input("請輸入題號：")
        config_path = CONFIG_DIR / f"{problem_id}.json"
        if config_path.is_file():
            break
        print(f"找不到題號 {problem_id} 的設定檔，請確認題號。")

    # 讀取 config json
    with open(config_path, "r", encoding="utf-8") as f:
        problem = json.load(f)


    ans_path = BASE_DIR / problem["reference"]


    # 執行判題
    judge = {}  # 用字典紀錄結果

    for case in problem['cases']:
        result = run_program(
            ans_path,
            case["stdin"]
        )

        status = judge_case(
            result,
            case["expected_stdout"]
        )

        judge[case["id"]] = status
        

    # 顯示統計結果
    print("===== Judge Summary =====")
    ac = 0
    for case_id, state in judge.items():
        print(f"{case_id:10}{state}")
        if state == "AC":
            ac += 1
    print()
    print(f"Passed: {ac} / {len(judge)}")


if __name__ == "__main__":
    main()