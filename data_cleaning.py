import pandas as pd
def remove_duplicates(df):
    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    print("Rows before cleaning:", before)
    print("Duplicates removed:", before - after)
    print("Rows after cleaning:", after)

    return df

def check_missing_values(df):
    print("\nMissing values per column:")
    print(df.isnull().sum())

    print("\nPercentage of missing values:")
    print((df.isnull().sum() / len(df) * 100).round(2))
def handle_missing_values(df):
    before = len(df)

    df = df.dropna()

    after = len(df)

    print("\nHandling missing values:")
    print("Rows before:", before)
    print("Rows removed:", before - after)
    print("Rows remaining:", after)

    return df
def check_data_types(df):
    print("\nData types:")
    print(df.dtypes)

    print("\nSample values:")
    print(df[["mileage", "engine", "max_power", "torque", "seats"]].head(10))
   
def convert_data_types(df):
    df = df.copy()

    columns = ['mileage', 'engine', 'max_power']
   

    for column in columns:
        df[column] = df[column].astype(str).str.split().str[0]
        df[column] = pd.to_numeric(df[column], errors='coerce')

    return df

def validate_data(df):
    print("\nMissing values after conversion:")
    print(df.isnull().sum())

    print("\nInvalid numerical values:")

    columns = [
        'selling_price',
        'km_driven',
        'mileage',
        'engine',
        'max_power',
        'seats'
    ]

    for column in columns:
        invalid = (df[column] < 0).sum()
        print(f"{column}: {invalid} negative values")

    print("\nZero engine values:", (df['engine'] == 0).sum())
    print("Zero mileage values:", (df['mileage'] == 0).sum())
    print("Zero selling prices:", (df['selling_price'] == 0).sum())
def handle_invalid_values(df):
    df = df.copy()

    invalid_mileage = (df['mileage'] == 0).sum()

    df['mileage'] = df['mileage'].replace(0, float('nan'))

    print("\nHandling invalid values:")
    print("Zero mileage values replaced:", invalid_mileage)
    print("Total records retained:", len(df))

    return df
def check_numerical_statistics(df):
    print("\nNumerical statistics:")
    print(df.describe())
def check_price_outliers(df):
    Q1 = df["selling_price"].quantile(0.25)
    Q3 = df["selling_price"].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df["selling_price"] < lower_bound) |
        (df["selling_price"] > upper_bound)
    ]

    print("\nSelling price outlier analysis:")
    print("Lower bound:", lower_bound)
    print("Upper bound:", upper_bound)
    print("Number of outliers:", len(outliers))
    print("\nTop 10 most expensive outliers:")
    print(outliers.sort_values("selling_price", ascending=False).head(10))
def save_cleaned_data(df):
    df.to_csv("data/cleaned_used_cars.csv", index=False)
    print("\nCleaned dataset saved successfully.")