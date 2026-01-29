# S3_PIPE_04.py
def parse_floats(values):
  for s in values:
    s = s.strip()
    try:
      yield float(s) * 2
    except ValueError:
      continue


input_data = ["10", "x", "5", "3"]
pipeline = parse_floats(input_data)
print(sum(pipeline))  # (20 + 10 + 6) = 36
