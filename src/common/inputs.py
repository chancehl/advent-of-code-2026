def get_input(path: str) -> str:
    """Reads an example input from disk"""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
