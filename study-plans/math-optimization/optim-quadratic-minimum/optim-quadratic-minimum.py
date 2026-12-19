def quadratic_minimum(a: float, b: float, c: float) -> dict:
    """
    Returns the minimizer and minimum value in a dictionary.
    """
    return {"x_star": -b/(2*a), "f_min": c-b**2/(4*a)}
