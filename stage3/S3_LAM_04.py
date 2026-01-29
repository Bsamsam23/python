# S3_LAM_04.py
nums = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda n: n % 2 == 0, nums))
squared = list(map(lambda n: n * n, evens))
total = sum(squared)
print(f"Evens: {evens}")
print(f"Squared: {squared}")
print(f"Sum: {total}")
