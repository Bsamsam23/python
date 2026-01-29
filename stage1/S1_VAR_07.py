# S1_VAR_07.py
import math

nan1 = float("nan")
try:
  nan2 = 0.0 / 0.0
except ZeroDivisionError:
  nan2 = float("nan")

print(f"nan1 == nan2: {nan1 == nan2}")  # False!
print(f"isNaN(nan1): {math.isnan(nan1)}")
print(f"isNaN(nan2): {math.isnan(nan2)}")
