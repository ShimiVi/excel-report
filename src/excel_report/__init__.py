from excel_report.reader import read_rows
from excel_report.validator import validate_row


def main() -> None:
    path = "data/sales_sample.xlsx"
    rows = read_rows(path)
    total = len(rows)
    valid = 0
    for number, row in enumerate(rows, start=2):
        problems = validate_row(row)
        if problems:
            for problem in problems:
                print(f"Row {number}: {problem}")
        else:
            valid += 1
    invalid = total - valid
    print(f"Total rows: {total}")
    print(f"Valid rows: {valid}")
    print(f"Invalid rows: {invalid}")

