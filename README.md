# Virtual column

Recruitment task for Cloudfide (Junior Data Engineer).

`add_virtual_column(df, role, new_column)` returns a copy of the DataFrame with
one extra column calculated from two existing ones:

```python
>>> fruits_sales
     name  quantity  price
0  banana        10     10
1   apple         3      1

>>> add_virtual_column(fruits_sales, "quantity * price", "total")
     name  quantity  price  total
0  banana        10     10    100
1   apple         3      1      3
```

If anything about the input is wrong, the function returns an empty DataFrame
instead of raising.

## Rules

* labels (both in `role` and in the DataFrame) may contain letters and
  underscores only
* supported operations: `+`, `-`, `*`
* spaces around the operator are optional
* both columns used in `role` have to exist in the DataFrame

## Notes

The expression is matched with a single regex instead of being evaluated, so
nothing from `role` ever reaches `eval()`. Only two operands are supported,
which is what the task describes; longer expressions like `a + b + c` fall into
the "invalid role" case and return an empty DataFrame.

## Running the tests

```
pip install -r requirements.txt
pytest
```

`test_virtual_column.py` holds the tests attached to the task,
`test_extra_cases.py` a few cases I added myself.
