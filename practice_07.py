from codepaw.problems import BASE_DIR, load_problem
from codepaw.judge import judge_problem, summarize_results
from pprint import pprint


problem = load_problem("202")

reference_path = BASE_DIR / problem["reference"]
submission_path = BASE_DIR / problem["example_submission"]

result = judge_problem(
    reference_path=reference_path,
    submission_path=submission_path,
    cases=problem["cases"],
    rules=problem["compare"]
)

summary = summarize_results(result)
pprint(summary)


