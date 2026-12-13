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

def check_data_types(df):
    print("\nData types:")
    print(df.dtypes)

    print("\nSample values:")
    print(df[["mileage", "engine", "max_power", "torque", "seats"]].head(10))