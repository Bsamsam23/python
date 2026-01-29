# S1_VAR_05.py
def is_truthy(v):
  return bool(v)


tests = [0, 1, "", "0", [], [0], {}, None]

for t in tests:
  print(f"Value: {str(t):<10} -> Truthy: {is_truthy(t)}")
