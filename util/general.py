"""
Stores non-specific domain functions that are used in multiple files.
"""


def split_types(value: str, delimiter: str = "/") -> set[str]:
    """Split a delimited value into its unique, stripped, non-empty parts."""
    return {part.strip() for part in value.split(delimiter) if part.strip()}


def list_to_parsed_set(
    unparsed_list: list[str], delimiter: str = "/"
) -> set[str]:
    """Return the unique parts found across many delimited values."""
    return set().union(*(split_types(v, delimiter) for v in unparsed_list))
