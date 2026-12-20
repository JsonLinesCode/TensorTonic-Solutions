import pandas as pd

def groupby_basics(data: dict, group_col: str, value_col: str) -> dict:
    """
    Returns sum, mean, and count dictionaries keyed by group label.
    """
    df = pd.DataFrame(data)
    gb = df.groupby(pd.Grouper(key=group_col))
    return {"sum": gb.sum().to_dict()[value_col],"mean": gb.mean().to_dict()[value_col],  "count":gb.count().to_dict()[value_col]}
