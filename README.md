# excel-report

[![excel-report](https://github.com/ShimiVi/excel-report/actions/workflows/ci.yml/badge.svg)](https://github.com/ShimiVi/excel-report/actions/workflows/ci.yml)

A small tool that reads an Excel file, checks sales rows, and prints a report of invalid rows.

## Install

Requires Python 3.13 and uv.

```bash
uv sync
```

## Usage

```bash
uv run excel-report <path-to-excel-file>
```

Example:

```bash
uv run excel-report data/sales_sample.xlsx
```

## Example output

```
Row 5: quantity must be positive
Row 6: missing price
Row 7: missing date
Row 8: missing product
Row 10: quantity is not a number
Total rows: 12
Valid rows: 7
Invalid rows: 5
```
