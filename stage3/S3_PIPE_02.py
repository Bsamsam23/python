# S3_PIPE_02.py
def compose(*fns):
  # Helper function that applies the pipeline to an initial value
  def helper(val):
    # We need to run functions RIGHT-TO-LEFT.
    # Example: compose(f, g, h) -> f(g(h(val)))
    for fn in reversed(fns):
      val = fn(val)
    return val

  return helper


add_one = lambda x: x + 1
double = lambda x: x * 2

# Compose means right-to-left application
# Result will be: double(add_one(5)) -> double(6) -> 12
composed = compose(double, add_one)
print(composed(5))
