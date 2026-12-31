"""檢查本機可信任的課堂題庫。只執行固定參考程式，不接受使用者提交。"""
import subprocess
import sys

import pytest

from codepaw.problems import BASE_DIR, load_problem


def problems():
    for group in range(1, 10):
        for number in range(1, 11):
            yield load_problem(f"{group}{number:02d}")


def test_catalog():
    for problem in problems():
        assert problem["statement"] and problem["title"]
        cases = problem["cases"]
        assert len(cases) >= 2
        assert len({c["id"] for c in cases}) == len(cases)
        assert len({(c["stdin"], tuple(sorted(c.get("input_files", {}).items())))
                    for c in cases}) == len(cases)
        example = problem["example_submission"]
        if example is not None:
            assert (BASE_DIR / example).is_file(), example


@pytest.mark.parametrize(
    "problem,case",
    [pytest.param(p, c, id=f"{p['id']}-{c['id']}")
     for p in problems() for c in p["cases"]],
)
def test_reference_snapshot(problem, case, tmp_path):
    """每筆測資從乾淨的資料夾開始，保留空白和末尾換行。"""
    pid = problem["id"]
    group = "references" if pid in {"508", "509", "510"} else pid[0]
    assert problem["reference"] == f"{group}/{pid}.py"
    files = case.get("input_files", {})
    expected = case["expected_files"]
    assert set(expected) == set(problem["compare"]["files"])
    assert files.keys() | expected.keys() <= {
        "read.txt", "read.dat", "data.txt", "data.dat", "write.txt"
    }
    for name, content in files.items():
        (tmp_path / name).write_text(content, encoding="utf-8")

    run = subprocess.run(
        [sys.executable, "-X", "utf8", BASE_DIR / problem["reference"]],
        cwd=tmp_path, input=case["stdin"], encoding="utf-8",
        capture_output=True, timeout=5,
    )
    assert run.returncode == 0, run.stderr
    assert run.stdout == case["expected_stdout"]
    for name, content in expected.items():
        assert (tmp_path / name).read_text(encoding="utf-8") == content
