from data_loading import load_data, inspect_data


def main():
    file_path = "data/used_cars.csv"

    df = load_data(file_path)

    inspect_data(df)


if __name__ == "__main__":
    main()