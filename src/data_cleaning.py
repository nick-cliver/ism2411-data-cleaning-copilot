import pandas as pd

def load_data(file_path):
    return pd.read_csv(file_path)

# load pandas and data file

def clean_column_names(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    return df
# cleaned column names and used copilot to assist