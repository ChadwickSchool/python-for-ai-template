# check_dataset.py
# Checks whether a CSV file will work as your dataset for the rest of the course.
#
# Run it from the top folder of your repository:
#
#     uv run check_dataset.py data/yourfile.csv target_column
#
# target_column is the name of the column you want a model to predict.
import os
import sys

import pandas as pd

MIN_ROWS = 200          # fewer rows than this leaves too little to test a model on
MAX_MEGABYTES = 50      # larger files are slow to load and should not go into git
MIN_NUMBER_COLUMNS = 3  # number columns besides the target, for the model to learn from
MAX_MISSING = 0.05      # at most 5 percent of the target may be blank
MAX_CLASSES = 10        # for a target that is a category
MIN_PER_CLASS = 20      # each category needs enough rows to learn from

failed = 0


def check(passed, message):
    """Print one PASS or FAIL line and keep count of the failures."""
    global failed
    if passed:
        print("PASS ", message)
    else:
        print("FAIL ", message)
        failed += 1


if len(sys.argv) != 3:
    print("Usage: uv run check_dataset.py data/yourfile.csv target_column")
    sys.exit(1)

path = sys.argv[1]
target = sys.argv[2]

# Check 1: the file is there and pandas can read it.
if not os.path.exists(path):
    print("FAIL ", path, "is not there. Check the spelling and the folder.")
    sys.exit(1)
try:
    df = pd.read_csv(path)
except Exception as error:
    print("FAIL  pandas could not read the file as CSV:", error)
    sys.exit(1)
check(True, f"read {path}: {len(df)} rows, {len(df.columns)} columns")

# Check 2: the file is small enough.
megabytes = os.path.getsize(path) / 1_000_000
check(megabytes <= MAX_MEGABYTES, f"file size {megabytes:.1f} MB (limit {MAX_MEGABYTES})")

# Check 3: enough rows.
check(len(df) >= MIN_ROWS, f"{len(df)} rows (need at least {MIN_ROWS})")

# Check 4: the target column exists. Nothing else can be checked without it.
if target not in df.columns:
    check(False, f"no column named {target!r}. The columns are: {df.columns.tolist()}")
    print(f"{failed} check(s) failed.")
    sys.exit(1)
check(True, f"target column {target!r} found")

# Check 5: the target is mostly filled in.
missing = df[target].isna().mean()
check(missing <= MAX_MISSING, f"{missing:.1%} of {target!r} is blank (limit {MAX_MISSING:.0%})")

# Check 6: enough number columns besides the target.
number_columns = [c for c in df.select_dtypes("number").columns if c != target]
check(len(number_columns) >= MIN_NUMBER_COLUMNS,
      f"{len(number_columns)} number columns besides the target (need at least {MIN_NUMBER_COLUMNS}): {number_columns}")

# Check 7: decide what kind of problem this is.
# A number target with many different values is a regression problem.
# Anything else is a classification problem, and each class needs enough rows.
values = df[target].dropna()
is_number = pd.api.types.is_numeric_dtype(values)
if is_number and values.nunique() > MAX_CLASSES:
    kind = "regression"
    check(True, f"{target!r} is a number with {values.nunique()} different values: a regression problem")
else:
    kind = "classification"
    counts = values.value_counts()
    check(2 <= len(counts) <= MAX_CLASSES,
          f"{target!r} has {len(counts)} classes (need 2 to {MAX_CLASSES}): a classification problem")
    check(counts.min() >= MIN_PER_CLASS,
          f"smallest class has {counts.min()} rows (need at least {MIN_PER_CLASS})")

if failed == 0:
    print(f"Your dataset passes. Problem type: {kind}.")
else:
    print(f"{failed} check(s) failed.")
    sys.exit(1)
