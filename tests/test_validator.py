from excel_report.validator import validate_row


def test_valid_row_has_no_problems():
    row = "2026-12-01", "Coffee", 3, 12.5, "Hadera"
    result = validate_row(row)
    assert result == []
