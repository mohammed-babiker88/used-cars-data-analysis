from data_loading import load_data, inspect_data
from data_cleaning import remove_duplicates
from data_cleaning import check_missing_values
from data_cleaning import handle_missing_values
from data_cleaning import check_data_types
from data_cleaning import convert_data_types
from data_cleaning import validate_data
from data_cleaning import handle_invalid_values
from data_cleaning import check_numerical_statistics
from data_cleaning import check_price_outliers
from data_cleaning import save_cleaned_data


def main():
    file_path = "data/used_cars.csv"

    df = load_data(file_path)

    inspect_data(df)

    df = remove_duplicates(df)

    check_missing_values(df)

    df = handle_missing_values(df)

    check_data_types(df)

    df = convert_data_types(df)

    print("\nData types after conversion:")
    print(df.dtypes)

    print("\nConverted numerical columns:")
    print(df[['mileage', 'engine', 'max_power']].head())

    validate_data(df)
    df = handle_invalid_values(df)
    check_numerical_statistics(df)
    check_price_outliers(df)
    validate_data(df)
    df = handle_invalid_values(df)
    check_numerical_statistics(df)
    check_price_outliers(df)
    save_cleaned_data(df)


if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()