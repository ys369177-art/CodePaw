import subprocess
import sys
from tempfile import TemporaryDirectory
from pathlib import Path


def run_program(
    program_path: Path,
    stdin: str,
    output_files: list[str] | None = None,
    timeout: float = 2.0,
    input_files: dict[str, str] | None = None
) -> dict:
    """執行指定的 Python 程式並回傳執行資訊。"""

    if output_files is None:
        output_files = []  # 將 None 轉為空 list，方便後續操作
    if input_files is None:
        input_files = {}

    # 初始化回傳字典
    result_dict = {
        "stdout": "",
        "stderr": "",
        "returncode": None,
        "timed_out": False,
        "files": {
            filename: None for filename in output_files
        }  # 先記錄預期檔名，就算後續 subprocess 逾時也會顯示預期檔名: None
    }


    # 建立獨立暫存目錄
    with TemporaryDirectory() as temp_dir:
        work_dir = Path(temp_dir)

        # 建立輸入檔案
        for filename, content in input_files.items():
            file_path = work_dir / filename
            file_path.write_text(content, encoding="utf-8")

        try:
            result = subprocess.run(
                [sys.executable, "-X", "utf8", program_path],
                cwd=work_dir,  # 在暫存目錄中執行行程
                input=stdin,
                capture_output=True,
                encoding="utf-8",
                timeout=timeout
            )
        except subprocess.TimeoutExpired:
            result_dict['timed_out'] = True
            return result_dict
    
        result_dict["stdout"] = result.stdout
        result_dict["stderr"] = result.stderr
        result_dict["returncode"] = result.returncode

        # 如果有輸出檔案，將內容存進files key裡
        for filename in output_files:
            file_path = work_dir / filename

            if file_path.is_file():
                content = file_path.read_text(encoding="utf-8")
                result_dict["files"][filename] = content


    return result_dict