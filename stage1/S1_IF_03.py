# S1_IF_03.py
def normalize_name(x):
  if not x:
    return "Anonymous"
  stripped = x.strip()
  if not stripped:
    return "Anonymous"
  return stripped


tests = ["", " ", None, " Ola "]
for t in tests:
  print(f"Input: {repr(t)} -> {normalize_name(t)}")
