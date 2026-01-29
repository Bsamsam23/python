# S1_VAR_04.py
a = [1, 2, 3]
b = [1, 2, 3]
print(f"a == b: {a == b}")  # True (same content)
print(f"a is b: {a is b}")  # False (different objects)

# is None example
val = None
if val is None:
  print("val is None")

# Use is for identity, == for equality.
