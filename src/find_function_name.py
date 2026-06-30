import numpy as np

from llm_sdk import Small_LLM_Model
from .models_json import FunctionDefinition


def find_function_name(
    input_ids: list[int],
    functions_data: list[FunctionDefinition],
    dict_id_and_token: dict[int, str],
    model: Small_LLM_Model,
) -> str:
    """Generate the function name using constrained decoding.

    Args:
        input_ids: The initial token ids of the prompt.
        functions_data: The list of available functions.
        dict_id_and_token: Mapping from token id to its text representation.
        model: The loaded language model instance.

    Returns:
        The exact name of the chosen function.
    """
    function_names = [f.name for f in functions_data]
    name_generated = ""

    while name_generated not in function_names:
        logits = model.get_logits_from_input_ids(input_ids)

        for i in range(len(logits)):
            token_text = dict_id_and_token.get(i)
            if token_text is None:
                logits[i] = float("-inf")
                continue
            candidate = name_generated + token_text
            is_valid = any(name.startswith(candidate) for name in function_names)
            if not is_valid:
                logits[i] = float("-inf")

        best_id = int(np.argmax(logits))
        name_generated += dict_id_and_token[best_id]
        input_ids.append(best_id)

    return name_generated
