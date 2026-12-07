from excel_report.validator import validate_row


def test_valid_row_has_no_problems():
    row = "2026-12-01", "Coffee", 3, 12.5, "Hadera"
    result = validate_row(row)
    assert result == []


def test_missing_date_is_reported():
    row = None, "Coffee", 3, 12.5, "Hadera"
    result = validate_row(row)
    assert result == ["missing date"]


def test_missing_product_is_reported():
    row = "2026-12-01", None, 3, 12.5, "Hadera"
    result = validate_row(row)
    assert result == ["missing product"]


def test_missing_price_is_reported():
    row = "2026-12-01", "Coffee", 3, None, "Hadera"
    result = validate_row(row)
    assert result == ["missing price"]


def test_missing_quantity_is_reported():
    row = "2026-12-01", "Coffee", None, 12.5, "Hadera"
    result = validate_row(row)
    assert result == ["missing quantity"]


def test_negative_quantity_is_reported():
    row = "2026-12-01", "Coffee", -3, 12.5, "Hadera"
    result = validate_row(row)
    assert result == ["quantity must be positive"]


def test_zero_quantity_is_reported():
    row = "2026-12-01", "Coffee", 0, 12.5, "Hadera"
    result = validate_row(row)
    assert result == ["quantity must be positive"]


def test_non_numeric_quantity_is_reported():
    row = "2026-12-01", "Coffee", "shimi", 12.5, "Hadera"
    result = validate_row(row)
    assert result == ["quantity is not a number"]


def test_missing_date_and_product_is_reported():
    row = None, None, 3, 12.5, "Hadera"
    result = validate_row(row)
    assert result == ["missing date", "missing product"]
