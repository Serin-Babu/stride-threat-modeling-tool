def get_components(app_data):
    """
    Returns a list of detected components
    from the YAML file.
    """
    components = app_data.get("components", {})

    return list(components.keys())