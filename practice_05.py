from codepaw.runner import run_program
from codepaw.problems import load_problem, BASE_DIR


problem_id = input("請輸入題號：")
problem = load_problem(problem_id)

ans_path = BASE_DIR / problem["reference"]

for case in problem["cases"]:

    result = run_program(
        program_path=ans_path,
        stdin=case["stdin"],
        input_files=case.get("input_files"),
        output_files=problem["compare"]["files"]
    )

    print(f"===== {case['id']} =====")
    print(f"Return Code: {result['returncode']}")
    print(f"Timeout: {result['timed_out']}")
    print(f"Error: {result['stderr']!r}")

    print("stdout 比對結果：")
    print(result["stdout"] == case["expected_stdout"])

    print("檔案比對結果：")
    print(result["files"] == case["expected_files"])

    print()