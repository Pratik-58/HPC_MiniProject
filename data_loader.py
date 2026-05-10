import pandas as pd

def load_data(file_path):
    print("Loading dataset...")
    try:
        df = pd.read_csv(file_path)
        print("Dataset loaded successfully.")
        return df
    except Exception as e:
        print("Error loading file:", e)
        return None