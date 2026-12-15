import os

def inspect_datasets(datasets):

    for name, df in datasets.items():

        print("\n" + "=" * 50)

        print("DATASET:", name.upper())

        print("=" * 50)

        print("Shape:", df.shape)

        print("\nColumn names:")

        print(df.columns.tolist())

        print("\nData types:")

        print(df.dtypes.value_counts())

        print("\nMissing values:")

        print("Total:", df.isnull().sum().sum())

        print(
            df.isnull().sum()
            .sort_values(ascending=False)
            .head(10)
        )

        print("\nDuplicate records:")

        print(df.duplicated().sum())

        print("\nSample records:")

        print(df.head(3).to_string(index=False))

        print("\nInspection completed:", name)

def save_inspection_report(datasets):

    base_dir = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    output_dir = os.path.join(base_dir, "outputs")

    os.makedirs(output_dir, exist_ok=True)

    report_path = os.path.join(
        output_dir,
        "dataset_inspection_report.txt"
    )

    with open(report_path, "w", encoding="utf-8") as file:

        for name, df in datasets.items():

            file.write("\n" + "=" * 60 + "\n")
            file.write(f"DATASET: {name.upper()}\n")
            file.write("=" * 60 + "\n")

            file.write(f"\nShape: {df.shape}\n")

            file.write(
                "\nColumns:\n" +
                str(df.columns.tolist())
            )

            file.write(
                "\n\nData Types:\n" +
                str(df.dtypes)
            )

            file.write(
                "\n\nMissing Values:\n" +
                str(df.isnull().sum())
            )

            file.write(
                "\n\nDuplicate Records: " +
                str(df.duplicated().sum())
            )

            file.write(
                "\n\nFirst 5 Records:\n" +
                df.head().to_string()
            )

    print("\nInspection report saved:", report_path)
