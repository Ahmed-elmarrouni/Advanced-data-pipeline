import os


def detect_file_type(filepath: str) -> str:
    """Detects the file type based on its extension."""
    _, ext = os.path.splitext(filepath)
    ext = ext.lower()

    if ext == ".csv":
        return "csv"
    if ext == ".json":
        return "json"
    if ext in [".xls", ".xlsx"]:
        return "excel"
    if ext == ".xml":
        return "xml"
    if ext == ".zip":
        return "archive"

    raise ValueError(f"Unsupported file format: {ext}")
