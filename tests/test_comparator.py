from codepaw.comparator import compare_results
import pytest


def make_run_result(
    stdout: str = "",
    stderr: str = "",
    returncode: int | None = 0,
    timed_out: bool = False,
    files: dict | None = None
) -> dict:

    return {
        "stdout": stdout,
        "stderr": stderr,
        "returncode": returncode,
        "timed_out": timed_out,
        "files": {} if files is None else files
    }


def test_correct_stdout():
    # Arrange
    reference = make_run_result(stdout="20\n")
    submission = make_run_result(stdout="20\n")

    rules = {
        "stdout": True,
        "files": [],
        "normalize_newlines": True
    }

    # Act
    result = compare_results(
        reference=reference,
        submission=submission,
        rules=rules
    )

    # Assert
    assert result["status"] == "AC"
    assert result["reason"] is None


@pytest.mark.parametrize(
    "ref, sub, expected",
    [
        # AC
        (
            {"stdout": "20\n"},
            {"stdout": "20\n"},
            {
                "status": "AC",
                "reason": None,
                "filename": None,
                "expected_output": None,
                "actual_output": None,
                "stderr": None
            }
        ),

        # WA
        (
            {"stdout": "20\n"},
            {"stdout": "25\n"},
            {
                "status": "WA",
                "reason": "stdout_mismatch",
                "filename": None,
                "expected_output": "20\n",
                "actual_output": "25\n",
                "stderr": None
            }
        ),

        # RE
        (
            {"stdout": "20\n"},
            {
                "returncode": 1,
                "stderr": "ZeroDivisionError"
            },
            {
                "status": "RE",
                "reason": "runtime_error",
                "filename": None,
                "expected_output": None,
                "actual_output": None,
                "stderr": "ZeroDivisionError"
            }
        ),

        # TLE
        (
            {"stdout": "20\n"},
            {"timed_out": True,
             "returncode": None},
            {
                "status": "TLE",
                "reason": "time_limit_exceeded",
                "filename": None,
                "expected_output": None,
                "actual_output": None,
                "stderr": None
            }
        ),
        # JE - reference runtime error
        (
            {
                "returncode": 1,
                "stderr": "ZeroDivisionError"
            },
            {"stdout": "20\n"},
            {
                "status": "JE",
                "reason": "reference_error",
                "filename": None,
                "expected_output": None,
                "actual_output": None,
                "stderr": None
            }
        ),
        # JE - reference timeout
        (
            {"timed_out": True,
             "returncode": None},
            {"stdout": "20\n"},
            {
                "status": "JE",
                "reason": "reference_error",
                "filename": None,
                "expected_output": None,
                "actual_output": None,
                "stderr": None
            }
        )
    ],
    ids=[
        "AC",
        "WA",
        "RE",
        "TLE",
        "JE-RE",
        "JE-TLE"
    ]
)
def test_compare_parametrized(ref, sub, expected):

    reference = make_run_result(**ref)
    submission = make_run_result(**sub)

    result = compare_results(
        reference=reference,
        submission=submission,
        rules={
            "stdout": True,
            "files": [],
            "normalize_newlines": True
        }
    )

    assert result == expected

@pytest.mark.parametrize(
        "ref, sub, expected",
        [
            # AC
            (
                {"files": {"write.txt": "Hello"}},
                {"files": {"write.txt": "Hello"}},
                {
                    "status": "AC",
                    "reason": None,
                    "filename": None,
                    "expected_output": None,
                    "actual_output": None,
                    "stderr": None
                }
            ),
            # WA: Wrong content
            (
                {"files": {"write.txt": "Hello"}},
                {"files": {"write.txt": "Hallo"}},
                {
                    "status": "WA",
                    "reason": "file_content_mismatch",
                    "filename": "write.txt",
                    "expected_output": "Hello",
                    "actual_output": "Hallo",
                    "stderr": None
                }
            ),
            # WA: Missing files
            (
                {"files": {"write.txt": "Hello"}},
                {"files": {"write.txt": None}},
                {
                    "status": "WA",
                    "reason": "missing_file",
                    "filename": "write.txt",
                    "expected_output": None,
                    "actual_output": None,
                    "stderr": None
                }
            ),
            # JE
            (
                {"files": {"write.txt": None}},
                {"files": {"write.txt": "Hello"}},
                {
                    "status": "JE",
                    "reason": "reference_missing_file",
                    "filename": "write.txt",
                    "expected_output": None,
                    "actual_output": None,
                    "stderr": None
                }
            ),
            # AC: Empty file
            (
                {"files": {"write.txt": ""}},
                {"files": {"write.txt": ""}},
                {
                    "status": "AC",
                    "reason": None,
                    "filename": None,
                    "expected_output": None,
                    "actual_output": None,
                    "stderr": None
                }
            )
        ],
        ids=[
            "AC",
            "WA-Wrong content",
            "WA-Missing file",
            "JE",
            "AC-Empty file"
        ]
)
def test_compare_files(ref, sub, expected):
    ref = make_run_result(**ref)
    sub = make_run_result(**sub)
    result = compare_results(
        reference=ref,
        submission=sub,
        rules={
            "stdout": False,
            "files": ["write.txt"],
            "normalize_newlines": True
        }
    )

    assert result == expected


@pytest.mark.parametrize(
        "ref, sub, normalize, expected",
        [
            (
                {"stdout": "A\nB\n"},
                {"stdout": "A\r\nB\r\n"},
                True,
                {
                    "status": "AC",
                    "reason": None,
                    "filename": None,
                    "expected_output": None,
                    "actual_output": None,
                    "stderr": None
                }
            ),
            (
                {"stdout": "A\nB\n"},
                {"stdout": "A\r\nB\r\n"},
                False,
                {
                    "status": "WA",
                    "reason": "stdout_mismatch",
                    "filename": None,
                    "expected_output": "A\nB\n",
                    "actual_output": "A\r\nB\r\n",
                    "stderr": None
                }
            ),
            (
                {"stdout": "A\nB\n"},
                {"stdout": "A\nB"},
                True,
                {
                    "status": "WA",
                    "reason": "stdout_mismatch",
                    "filename": None,
                    "expected_output": "A\nB\n",
                    "actual_output": "A\nB",
                    "stderr": None
                }
            )
        ]
)
def test_compare_newlines(ref, sub, normalize, expected):
    ref = make_run_result(**ref)
    sub = make_run_result(**sub)
    result = compare_results(
        reference=ref,
        submission=sub,
        rules={
            "stdout": True,
            "files": [],
            "normalize_newlines": normalize
        }
    )

    assert result == expected
