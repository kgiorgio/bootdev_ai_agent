import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        completed_process = subprocess.run(
        ["python", file_path, *args],  # command + script + extra args
        cwd=working_directory,         # run from this directory
        capture_output=True,           # grab stdout and stderr
        text=True,                     # get strings instead of bytes
        timeout=30                     # stop after 30 seconds
        )

        stdout = completed_process.stdout or ""
        stderr = completed_process.stderr or ""

        if not stdout.strip() and not stderr.strip():
            return "No output produced"        
    
        result = f"STDOUT:{stdout}\nSTDERR:{stderr}"

        if completed_process.returncode != 0:
            result += f"\nProcess exited with code {completed_process.returncode}"

        return result 

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path where the file is saved, relative to the working directory.",
            ),
        },
    ),
)