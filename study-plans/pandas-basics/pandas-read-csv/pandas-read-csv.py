import pandas as pd

def create_dataframe(data: dict) -> dict:
    """
    Returns a dictionary with data, shape [rows, columns], and ordered column names.
    """
    df = pd.DataFrame(data)
    return {"data":df.to_dict("list"), "shape":[df.shape[0], df.shape[1]], "columns": df.columns.to_list()}
