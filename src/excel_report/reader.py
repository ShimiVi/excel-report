from openpyxl import load_workbook


def read_rows(path):
    wb = load_workbook(path)
    ws = wb.active
    return list(ws.iter_rows(min_row=2, values_only=True))
