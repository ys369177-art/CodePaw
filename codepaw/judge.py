from pathlib import Path

from .runner import run_program
from .comparator import compare_results

def judge_case(
    reference_path: Path,
    submission_path: Path,
    case: dict,
    rules: dict,
    timeout: float = 2.0
) -> dict:
    """執行參考程式與學生程式，回傳單筆判題結果。"""

    # 1. 取得 stdin 與 input_files
    stdin = case["stdin"]
    input_files = case.get("input_files")
    output_files = rules.get("files")


    # 2. 執行老師的參考程式
    ref = run_program(
        reference_path,
        stdin=stdin,
        output_files=output_files,
        timeout=timeout,
        input_files=input_files
    )
    # 3. 執行學生的作答程式
    submit = run_program(
        submission_path,
        stdin=stdin,
        output_files=output_files,
        timeout=timeout,
        input_files=input_files
    )
    # 4. 比較兩份執行結果
    result = compare_results(
        reference=ref,
        submission=submit,
        rules=rules
    )
    # 5. 加入 case_id
    result["case_id"] = case["id"]

    # 6. 回傳結果
    return result


def judge_problem(
    reference_path: Path,
    submission_path: Path,
    cases: list[dict],
    rules: dict,
    timeout: float = 2.0
) -> list[dict]:
    """執行所有測資，回傳每筆判題結果。"""

    # 1. 建立空的結果清單
    problem_result = []

    # 2. 逐一取得測資
    for case in cases:
        # 3. 呼叫 judge_case()
        case_result = judge_case(
            reference_path=reference_path,
            submission_path=submission_path,
            case=case,
            rules=rules,
            timeout=timeout
        )
        # 4. 將判題結果加入清單
        problem_result.append(case_result)
    # 5. 回傳完整結果清單
    return problem_result


def summarize_results(results: list[dict]) -> dict:
    """統計所有測資的判題結果。"""

    # 1. 取得測資總數
    total = len(results)
    # 2. 初始化各判題狀態的計數字典
    summary = {
        "total": total,
        "valid_total": total,
        "passed": 0,
        "failed": 0,
        "pass_rate": 0.0,
        "status_counts": {
            "AC": 0,
            "WA": 0,
            "RE": 0,
            "TLE": 0,
            "JE": 0
        }
    }
    if total == 0:
        return summary
    
    # 3. 遍歷所有結果，統計各狀態的數量
    counts = summary["status_counts"]

    for case in results:
        status = case["status"]
        counts[status] = counts.get(status, 0) + 1

        if status == "JE":
            summary["valid_total"] -= 1
    
    if summary["valid_total"] == 0:
        summary["pass_rate"] = None
        return summary

    # 4. 計算通過與未通過的數量
    summary["passed"] = summary["status_counts"]["AC"]
    summary["failed"] = summary["valid_total"] - summary["passed"]

    # 5. 計算通過率
    summary["pass_rate"] = round(summary["passed"] / summary["valid_total"] *100, 2)

    # 6. 回傳統計結果
    return summary