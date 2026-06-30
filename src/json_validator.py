import json
import sys
from typing import Any

from pydantic import TypeAdapter, ValidationError

from .models_json import FunctionDefinition, PromptTest


def load_json_file(file_name: str) -> Any:
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: file not found — '{file_name}'")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: invalid JSON in '{file_name}' — {e}")
        sys.exit(1)
    except PermissionError:
        print(f"Error: permission denied — cannot read '{file_name}'")
        sys.exit(1)
    except IsADirectoryError:
        print(f"Error: '{file_name}' is a directory, not a file")
        sys.exit(1)
    except UnicodeDecodeError:
        print(f"Error: cannot decode '{file_name}' — invalid encoding")
        sys.exit(1)
    except OSError as e:
        print(f"Error: {e}")
        sys.exit(1)


def load_functions_definition(file_name: str) -> list[FunctionDefinition]:
    raw_data = load_json_file(file_name)
    try:
        return TypeAdapter(list[FunctionDefinition]).validate_python(raw_data)
    except ValidationError as e:
        print(f"Error: invalid structure in '{file_name}' — {e}")
        sys.exit(1)


def load_prompts(file_name: str) -> list[PromptTest]:
    raw_data = load_json_file(file_name)
    try:
        return TypeAdapter(list[PromptTest]).validate_python(raw_data)
    except ValidationError as e:
        print(f"Error: invalid structure in '{file_name}' — {e}")
        sys.exit(1)
