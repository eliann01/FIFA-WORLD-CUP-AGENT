def ok(data=None, message: str = "") -> dict:
    """Wrap any payload in the standard success envelope."""
    return {"success": True, "data": data, "message": message}
