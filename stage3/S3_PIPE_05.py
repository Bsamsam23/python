# S3_PIPE_05.py
lines = [
    "INFO: user=42 action=login", "ERROR: disk full",
    "INFO: user=99 action=logout"
]
ids = []

for line in lines:
  if line.startswith("INFO:"):
    # Extract user part
    parts = line.split()
    for part in parts:
      if part.startswith("user="):
        try:
          ids.append(int(part.split("=")[1]))
        except:
          pass

print(ids)
