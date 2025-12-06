import pandas as pd

def load_data(file_path):
    return pd.read_csv(file_path)

# load pandas and data file

def clean_column_names(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    return df
# cleaned column names and used copilot to assist
def strip_whitespace(df):
    df["ProdName"] = df["ProdName"].str.strip().str.title()
    df["CATEGORY"] = df["CATEGORY"].str.strip().str.title()
    return df
# stripped whitespace from specific columns and standardized case