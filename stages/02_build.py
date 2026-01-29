import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

def main():
    input_file = "download/interactions.tsv"
    output_file = "brick/data.parquet"
    
    os.makedirs("brick", exist_ok=True)
    
    print(f"Reading {input_file}...")
    # The file might have some encoding issues or quoting issues, common in bio tsvs
    # usage of low_memory=False to avoid mixed types warnings
    try:
        df = pd.read_csv(input_file, sep='\t', low_memory=False)
    except Exception as e:
        print(f"Error reading with pandas: {e}")
        # fallback to python engine if c engine fails
        df = pd.read_csv(input_file, sep='\t', engine='python')

    print(f"Data shape: {df.shape}")
    print(df.head())
    
    # Standardize column names (lowercase, underscore)
    df.columns = [c.lower().replace(' ', '_') for c in df.columns]
    
    print(f"Writing to {output_file}...")
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_file)
    print("Done.")

if __name__ == "__main__":
    main()
