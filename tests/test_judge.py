from codepaw.judge import summarize_results
import pytest
from pathlib import Path
from unittest.mock import patch


from codepaw.judge import judge_case
def test_summarize_all_ac():
    # Arrange
    results = [
        {"status": "AC"},
        {"status": "AC"},
        {"status": "AC"}
    ]

    # Act
    summary = summarize_results(results)

    # Assert
    assert summary["total"] == 3
    assert summary["valid_total"] == 3
    assert summary["passed"] == 3
    assert summary["failed"] == 0
    assert summary["pass_rate"] == 100.0

    assert summary["status_counts"] == {
        "AC": 3,
        "WA": 0,
        "RE": 0,
        "TLE": 0,
        "JE": 0
    }


def test_summarize_mixed():
    results = [
        {"status": "AC"},
        {"status": "WA"},
        {"status": "RE"},
        {"status": "JE"},
        {"status": "TLE"},
    ]

    summary = summarize_results(results)

    assert summary["total"] == 5
    assert summary["valid_total"] == 4
    assert summary["passed"] == 1
    assert summary["failed"] == 3
    assert summary["pass_rate"] == 25.0

    assert summary["status_counts"] == {
        "AC": 1,
        "WA": 1,
        "RE": 1,
        "TLE": 1,
        "JE": 1
    }


def test_summarize_empty():
    results = []

    summary = summarize_results(results)

    assert summary["total"] == 0
    assert summary["valid_total"] == 0
    assert summary["passed"] == 0
    assert summary["failed"] == 0
    assert summary["pass_rate"] == 0.0

    assert summary["status_counts"] == {
        "AC": 0,
        "WA": 0,
        "RE": 0,
        "TLE": 0,
        "JE": 0
    }


def test_summarize_all_je():
    results = [
        {"status": "JE"},
        {"status": "JE"},
        {"status": "JE"}
    ]

    summary = summarize_results(results)

    assert summary["total"] == 3
    assert summary["valid_total"] == 0
    assert summary["passed"] == 0
    assert summary["failed"] == 0
    assert summary["pass_rate"] is None

    assert summary["status_counts"] == {
        "AC": 0,
        "WA": 0,
        "RE": 0,
        "TLE": 0,
        "JE": 3
    }


def test_summarize_new_status():
    results = [
        {"status": "AC"},
        {"status": "AC"},
        {"status": "MLE"}
    ]

    summary = summarize_results(results)

    # Assert
    assert summary["total"] == 3
    assert summary["valid_total"] == 3
    assert summary["passed"] == 2
    assert summary["failed"] == 1
    assert summary["pass_rate"] == 66.67

    assert summary["status_counts"] == {
        "AC": 2,
        "WA": 0,
        "RE": 0,
        "TLE": 0,
        "JE": 0,
        "MLE": 1
    }

@pytest.mark.parametrize(
    "statuses, expected",
    [
        (
            ["AC", "AC", "AC"],
            {
                "total": 3,
                "valid_total": 3,
                "passed": 3,
                "failed": 0,
                "pass_rate": 100.0,
                "status_counts": {
                    "AC": 3,
                    "WA": 0,
                    "RE": 0,
                    "TLE": 0,
                    "JE": 0
                }
            }
        ),
        (
            ["AC", "WA", "RE", "JE", "TLE"],
            {
                "total": 5,
                "valid_total": 4,
                "passed": 1,
                "failed": 3,
                "pass_rate": 25.0,
                "status_counts": {
                    "AC": 1,
                    "WA": 1,
                    "RE": 1,
                    "TLE": 1,
                    "JE": 1
                }
            }
        ),
        (
            [],
            {
                "total": 0,
                "valid_total": 0,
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
        ),
        (
            ["JE", "JE", "JE"],
            {
                "total": 3,
                "valid_total": 0,
                "passed": 0,
                "failed": 0,
                "pass_rate": None,
                "status_counts": {
                    "AC": 0,
                    "WA": 0,
                    "RE": 0,
                    "TLE": 0,
                    "JE": 3
                }
            }
        ),
        (
            ["AC", "AC", "MLE"],
            {
                "total": 3,
                "valid_total": 3,
                "passed": 2,
                "failed": 1,
                "pass_rate": 66.67,
                "status_counts": {
                    "AC": 2,
                    "WA": 0,
                    "RE": 0,
                    "TLE": 0,
                    "JE": 0,
                    "MLE": 1
                }
            }
        )
    ],
    ids=[
        "all_ac",
        "mixed",
        "empty",
        "all_je",
        "new_status"
    ]
)
def test_summarize_parametrized(statuses, expected):

    # 1. 將 statuses 轉換成 results
    results = [
        {"status": status} for status in statuses
    ]

    # 2. 呼叫 summarize_results()
    summary = summarize_results(results)

    # 3. 驗證完整的回傳字典
    assert summary == expected


def test_judge_case_with_mock():
    # Arrange
    reference_path = Path("teacher.py")
    submission_path = Path("student.py")

    case = {
        "id": "sample",
        "stdin": "10\n"
    }

    rules = {
        "stdout": True,
        "files": [],
        "normalize_newlines": True
    }

    reference_result = {
        "stdout": "20\n",
        "stderr": "",
        "returncode": 0,
        "timed_out": False,
        "files": {}
    }

    submission_result = {
        "stdout": "25\n",
        "stderr": "",
        "returncode": 0,
        "timed_out": False,
        "files": {}
    }

    # Act
    with patch("codepaw.judge.run_program") as mock_runner:

        mock_runner.side_effect = [
            reference_result,
            submission_result
        ]

        result = judge_case(
            reference_path=reference_path,
            submission_path=submission_path,
            case=case,
            rules=rules,
            timeout=5
        )

    # Assert

    # 1. 確認回傳的 status
    assert result["status"] == "WA"

    # 2. 確認回傳的 reason
    assert result["reason"] == "stdout_mismatch"

    # 3. 確認回傳的 case_id
    assert result["case_id"] == "sample"

    # 4. 確認總呼叫次數
    assert mock_runner.call_count == 2

    # 5. 取得第一次與第二次呼叫紀錄
    first_call = mock_runner.call_args_list[0]
    second_call = mock_runner.call_args_list[1]

    # 6. 確認兩次傳入的程式路徑
    assert first_call.args[0] == reference_path
    assert second_call.args[0] == submission_path

    # 7. 確認兩次傳入的 stdin
    assert first_call.kwargs["stdin"] == "10\n"
    assert second_call.kwargs["stdin"] == "10\n"

    # 8. 確認兩次傳入的 timeout
    assert first_call.kwargs["timeout"] == 5
    assert second_call.kwargs["timeout"] == 5

    # 9. 確認 stdout
    assert result["expected_output"] == "20\n"
    assert result["actual_output"] == "25\n"