import pandas as pd
print([m for m in dir(pd.DataFrame) if "na" in m.lower() or "drop" in m.lower()])
help(pd.DataFrame.sum)
def handle_missing(data: dict, fill_value: float) -> dict:
    """
    Returns null_counts as a dictionary of integers and cleaned_data as a dictionary of lists.
    """
    df = pd.DataFrame(data)
    null_counts = df.isna().sum().to_dict()
    cleaned_data = df.fillna(fill_value).to_dict('list')
    return {"null_counts": null_counts, "cleaned_data": cleaned_data}
