from excel_report.reader import read_rows


def main() -> None:
    path = "data/sales_sample.xlsx"
    rows = read_rows(path)
    print(len(rows))
