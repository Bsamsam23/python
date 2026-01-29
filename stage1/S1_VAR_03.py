# S1_VAR_03.py
# List: Mutable
lst = [1, 2, 3]
lst[0] = 99
print(f"Modified List: {lst}")

# Tuple: Immutable
tup = (1, 2, 3)
try:
  tup[0] = 99
except TypeError as e:
  print(f"Tuple Error: {e}")

# Explanation: Lists are mutable sequences, meaning their contents can be changed in place.
# Tuples are immutable sequences; once created, their contents cannot be changed.
