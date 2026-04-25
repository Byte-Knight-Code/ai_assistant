import os
import subprocess
import sys


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = (
            os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        )

        if not valid_target_file:
            return f'Error: Cannot run "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" is not a file'

        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        cmd = [sys.executable, target_file]
        if args:
            cmd.extend(args)

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=working_dir_abs
        )

        output = result.stdout
        if result.stderr:
            output += result.stderr

        return output if output else "(no output)"

    except Exception as e:
        return f"Error: {e}"