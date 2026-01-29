# S2_LIST_01.py
def clean_numbers(values):
  cleaned = []
  for s in values:
    s = s.strip()
    try:
      cleaned.append(float(s))
    except ValueError:
      continue
  return cleaned


print(clean_numbers([" 1 ", "x", "2"]))
