import itertools

def expand_grid(params: dict):
    """Expand a dict of lists into a list of dicts with all combinations.
    Non-list values are kept as is."""
    keys = list(params.keys())
    values = [v if isinstance(v, (list, tuple)) else [v] for v in params.values()]
    for combo in itertools.product(*values):
        yield dict(zip(keys, combo))
