from .json_validator import load_functions_definition, load_prompts
from .build_id_to_token import build_id_to_token
from .create_prompt import create_prompt
from .parsing import parsing
from .find_function_name import find_function_name


def main() -> None:
    args = parsing()
    functions_data = load_functions_definition(args.functions_definition)
    prompts_data = load_prompts(args.input)
    model, dict_id_and_token = build_id_to_token()

    for prompt_obj in prompts_data:
        text = create_prompt(prompt_obj.prompt, functions_data)
        input_ids = model.encode(text)[0].tolist()
        name_generated = find_function_name(input_ids, functions_data, dict_id_and_token, model)
        print(f"Prompt: {prompt_obj.prompt}")
        print(f"Function chosen: {name_generated}")


if __name__ == "__main__":
    main()
