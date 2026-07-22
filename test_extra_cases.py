"""Extra cases I wanted to cover on top of the tests from the task."""

import pandas as pd
import pytest

from solution import add_virtual_column


def test_example_from_the_task():
    fruits_sales = pd.DataFrame(
        {"name": ["banana", "apple"], "quantity": [10, 3], "price": [10, 1]}
    )
    sales_total = add_virtual_column(fruits_sales, "quantity * price", "total")
    assert list(sales_total.columns) == ["name", "quantity", "price", "total"]
    assert sales_total["total"].tolist() == [100, 3]


def test_source_dataframe_is_not_modified():
    df = pd.DataFrame([[2, 3]] * 2, columns=["label_one", "label_two"])
    add_virtual_column(df, "label_one * label_two", "label_three")
    assert list(df.columns) == ["label_one", "label_two"]


def test_works_with_floats():
    df = pd.DataFrame([[1.5, 2.5]], columns=["price", "tax"])
    result = add_virtual_column(df, "price + tax", "gross")
    assert result["gross"].tolist() == [4.0]


def test_same_column_used_twice():
    df = pd.DataFrame([[3, 9]] * 2, columns=["label_one", "label_two"])
    result = add_virtual_column(df, "label_one * label_one", "label_three")
    assert result["label_three"].tolist() == [9, 9]


def test_existing_column_is_overwritten():
    df = pd.DataFrame([[1, 2, 0]] * 2, columns=["label_one", "label_two", "label_three"])
    result = add_virtual_column(df, "label_one + label_two", "label_three")
    assert list(result.columns) == ["label_one", "label_two", "label_three"]
    assert result["label_three"].tolist() == [3, 3]


@pytest.mark.parametrize(
    "role",
    [
        "label_one / label_two",
        "label_one ** label_two",
        "label_one + label_two + label_one",
        "label_one +",
        "label_one",
        "label_one + 2",
        "",
        "   ",
    ],
)
def test_unsupported_roles(role):
    df = pd.DataFrame([[1, 1]] * 2, columns=["label_one", "label_two"])
    assert add_virtual_column(df, role, "label_three").empty


@pytest.mark.parametrize("new_column", ["", "label three", "label.three", "3", "labęl"])
def test_invalid_new_column(new_column):
    df = pd.DataFrame([[1, 1]] * 2, columns=["label_one", "label_two"])
    assert add_virtual_column(df, "label_one + label_two", new_column).empty


def test_numeric_column_label_is_invalid():
    df = pd.DataFrame([[1, 1]] * 2, columns=["label_one", 2])
    assert add_virtual_column(df, "label_one + label_one", "label_three").empty
