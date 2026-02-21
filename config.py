import os
from pathlib import Path

link = input("Enter the URL of the book: ")

def get_file_paths(input_dir="input_images", output_dir="output_pdf", filename="result.pdf"):
    base_path = Path.cwd()  
    in_path = base_path / input_dir
    out_path = base_path / output_dir
    full_out_file = out_path / filename


    in_path.mkdir(parents=True, exist_ok=True)
    out_path.mkdir(parents=True, exist_ok=True)

  
    return {
        "input": in_path,
        "output": out_path,
        "final_file": full_out_file,
        "status": "Directories ready"
    }

