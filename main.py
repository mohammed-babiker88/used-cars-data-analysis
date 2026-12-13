from data_loading import load_data, inspect_data
from data_cleaning import remove_duplicates, check_missing_values, handle_missing_values, check_data_types
def main():
    file_path = "data/used_cars.csv"

    df = load_data(file_path)

    inspect_data(df)

    df = remove_duplicates(df)

    check_missing_values(df)
    df = handle_missing_values(df)
    check_data_types(df)


if __name__ == "__main__":
    main()