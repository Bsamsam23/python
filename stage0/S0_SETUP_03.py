# S0_SETUP_03.py
def eq(actual, expected):
  if actual != expected:
    raise AssertionError(f"Expected {expected}, but got {actual}")
  print(f"OK: {actual}")


# Example usage
eq(1 + 1, 2)
