import sys

from openpyxl.utils.exceptions import InvalidFileException

from excel_report.reader import read_rows
from excel_report.validator import validate_row


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: excel-report <path-to-excel-file>", file=sys.stderr)
        sys.exit(1)
    path = sys.argv[1]
    try:
        rows = read_rows(path)
    except FileNotFoundError:
        print(f"Error: file not found: {path}", file=sys.stderr)
        sys.exit(1)
    except InvalidFileException:
        print(f"Error: unsupported file format: {path}", file=sys.stderr)
        sys.exit(1)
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
