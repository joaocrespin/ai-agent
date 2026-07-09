import os
from config import MAX_CHARACTERS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_working_directory, file_path))
        valid_target_dir = os.path.commonpath([absolute_working_directory, target_file]) == absolute_working_directory

        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_file, "r") as f:
            file_content = f.read(MAX_CHARACTERS)
            
            if f.read(1):
                file_content += f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters]'

        return file_content
    
    except Exception as e:
        return f"Error: {e}"
    
schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Lists the contents of a file in a specified directory relative to the working directory, providing the working directory and file path",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative file path",
                },
            },
        },
    },
}
