# S3_PIPE_01.py
def pipe(*fns):

  def helper(val):
    for fn in fns:
      val = fn(val)
    return val

  return helper


inc = lambda x: x + 1
dbl = lambda x: x * 2
piped = pipe(inc, dbl)
print(piped(5))  # (5+1)*2 = 12
