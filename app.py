def session(required, optional, supported):
    required = set(required)
    optional = set(optional)
    supported = set(supported)
    missing = sorted(required - supported)
    return {"allowed": not missing, "missing": missing,
            "enabled_optional": sorted(optional & supported)}
