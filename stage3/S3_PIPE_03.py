# S3_PIPE_03.py
pipeline = pipe(
    lambda s: s.strip(),
    lambda s: s.lower(),
    lambda s: " ".join(s.split())  # collapse multiple spaces
)

print(f"'{pipeline('   Ala   Ma   Kota   ')}'")
