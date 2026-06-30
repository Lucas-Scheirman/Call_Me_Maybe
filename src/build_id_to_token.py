from typing import Tuple

from llm_sdk import Small_LLM_Model

from .json_validator import load_json_file


def build_id_to_token() -> Tuple[Small_LLM_Model, dict[int, str]]:

    model = Small_LLM_Model()
    vocab_path = model.get_path_to_vocab_file()
    token_to_id = load_json_file(vocab_path)
    id_to_token = {_id: token for token, _id in token_to_id.items()}
    return model, id_to_token
