"""載入專案內的題目設定。題庫內容供後端使用。"""
import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
CONFIG_DIR = BASE_DIR / "configs"


def load_problem(problem_id: str) -> dict:
    """按三位數題號讀取設定，不接受任意檔案路徑。"""
    if not re.fullmatch(r"[1-9][0-9]{2}", problem_id):
        raise ValueError("題號必須是三位數")
    path = CONFIG_DIR / f"{problem_id}.json"
    problem = json.loads(path.read_text(encoding="utf-8"))
    if problem["id"] != problem_id:
        raise ValueError(f"{path.name} 與題號不符")
    return problem
