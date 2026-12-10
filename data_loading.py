import pandas as pd


def load_data(file_path):
    """
    Load the used cars dataset from a CSV file.
    """
    df = pd.read_csv(file_path)
    return df
def inspect_data(df):
    """
    Inspect the structure and quality of the dataset.
    """
    print("\n--- First Five Records ---")
    print(df.head())

    print("\n--- Dataset Dimensions ---")
    print(df.shape)

    print("\n--- Column Names ---")
    print(df.columns.tolist())

    print("\n--- Data Types ---")
    print(df.dtypes)

    print("\n--- Missing Values ---")
    print(df.isnull().sum())

    print("\n--- Duplicate Records ---")
    print(df.duplicated().sum())

    print("\n--- Descriptive Statistics ---")
    print(df.describe())