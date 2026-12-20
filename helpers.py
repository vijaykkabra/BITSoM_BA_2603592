import numpy as np
import pandas as pd
from scipy import stats

def load_csv(path):
    return pd.read_csv(path)

def drop_exact_duplicates(df):
    return df.drop_duplicates(keep="first")

def count_distinct(series):
    return int(series.dropna().nunique())

def fmt(x):
    if isinstance(x, (bool, np.bool_)):
        return "yes" if x else "no"
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    if isinstance(x, (float, np.floating)):
        return f"{float(x):.4f}"
    return str(x)
