import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_working_directory, file_path))
        valid_target_dir = os.path.commonpath([absolute_working_directory, target_file]) == absolute_working_directory
       
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
      
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
      
        if file_path[-3:] not in ".py":
             return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args:
            command.extend(args)
        
        process = subprocess.run(command,text=True, timeout=30, capture_output=True)

        output = ""
        if process.returncode != 0:
            output += f"Process exited with code {process.returncode}\n"
        
        if process.stderr == None and process.stdout == None:
            output += "No output produced"
        else:
            output += f"STDOUT: {process.stdout}\nSTDERR:{process.stderr}\n"

        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run a python file with specified arguments if given",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative file path",
                },
                "args": {
                    "type": "string",
                    "description": "Arguments used to change the behavior of the program",
                },
            },
        },
    },
}
