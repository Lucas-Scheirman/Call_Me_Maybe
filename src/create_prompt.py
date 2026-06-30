from .models_json import FunctionDefinition


def create_prompt(prompt: str, functions_data: list[FunctionDefinition]) -> str:
    """Build the text prompt asking the model to choose a function.

    Args:
        prompt: The user's natural language question.
        functions_data: The list of available functions to choose from.

    Returns:
        The full text to encode and send to the model.
    """
    all_function_str = ""
    for function_obj in functions_data:
        all_function_str += f"{function_obj.name}: {function_obj.description}\n"

    return (
        f"Voici le contexte, tu as une question ci-dessous et tu dois\
        choisir parmi ces fonctions "
        f"en me retournant exactement son nom de fonction.\n"
        f"{all_function_str}"
        f"Question : {prompt}\n"
        f"Function a renvoyer: "
    )
