
import pandas as pd
import os


def analyze_dataset(file_path):
    """
    Analyze a CSV dataset and return a structured report.
    """

    if not os.path.exists(file_path):
        return "Error: Dataset file not found."

    try:
        df = pd.read_csv(file_path)

        report = {
            "file_name": os.path.basename(file_path),
            "rows": len(df),
            "columns": len(df.columns),
            "column_names": df.columns.tolist(),
            "data_types": df.dtypes.astype(str).to_dict(),
            "missing_values": df.isnull().sum().to_dict(),
            "duplicate_rows": int(df.duplicated().sum()),
            "numeric_summary": df.describe().to_dict()
        }

        return report

    except Exception as error:
        return f"Dataset analysis error: {error}"


if __name__ == "__main__":
    print("AI & ML Dataset Analyzer")
    print("------------------------")

    path = input("Enter CSV file path: ").strip().strip('"')

    result = analyze_dataset(path)

    if isinstance(result, dict):
        print("\nDataset Analysis Report")
        print("=======================")

        for key, value in result.items():
            print(f"\n{key}:")
            print(value)
    else:
        print(result)
