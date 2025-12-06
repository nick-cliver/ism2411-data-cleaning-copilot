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
def handle_missing_values(df):
    df = df.dropna(subset=["price", "qty", "date_sold"])
    return df
# dropped missing values assisted by copilot
def remove_invalid_rows(df):
    df["price"] = pd.to_numeric(df["price"], errors='coerce')
    df["qty"] = pd.to_numeric(df["qty"], errors='coerce')
    df = df[(df["price"] >= 0) & (df["qty"] >= 0)]
    return df
#removed invaid rows
def save_cleaned_data(df, output_path):
    df.to_csv(output_path, index=False)
# saved cleaned data to a new file


#given text block to complete pipeline
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())
