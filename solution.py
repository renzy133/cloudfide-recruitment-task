import re
from operator import add, mul, sub

import pandas

# Column labels may contain letters and underscores only.
LABEL = r"[A-Za-z_]+"
ROLE_RE = re.compile(rf"\s*({LABEL})\s*([-+*])\s*({LABEL})\s*")

OPERATIONS = {"+": add, "-": sub, "*": mul}


def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    """Add a column calculated from two existing ones.

    role is a simple expression like "quantity * price". If the expression or
    any of the labels is not valid, an empty DataFrame is returned.
    """
    parsed = ROLE_RE.fullmatch(role)
    if parsed is None:
        return pandas.DataFrame([])

    if not re.fullmatch(LABEL, new_column):
        return pandas.DataFrame([])

    labels = [str(label) for label in df.columns]
    if not all(re.fullmatch(LABEL, label) for label in labels):
        return pandas.DataFrame([])

    left, operation, right = parsed.groups()
    if left not in labels or right not in labels:
        return pandas.DataFrame([])

    result = df.copy()
    result[new_column] = OPERATIONS[operation](result[left], result[right])
    return result
