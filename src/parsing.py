import argparse


def parsing() -> argparse.Namespace:
    """Parse command-line arguments for the function calling tool.

    Returns:
        The parsed arguments containing functions_definition, input, and output paths.
    """
    parser = argparse.ArgumentParser(
        description="Function calling tool: translates natural language prompts into function calls"
    )
    parser.add_argument(
        "--functions_definition",
        default="data/input/functions_definition.json",
        help="Path to the functions definition file",
    )
    parser.add_argument(
        "--input",
        default="data/input/function_calling_tests.json",
        help="Path to the input prompts file",
    )
    parser.add_argument(
        "--output",
        default="data/output/function_calling_results.json",
        help="Path to the output file",
    )
    return parser.parse_args()
