# stage3/S3_PIPE_06.py# S3_PIPE_06.py
def pipe_safe(*fns):

  def helper(val):
    try:
      for fn in fns:
        val = fn(val)
      return {"ok": True, "value": val}
    except Exception as e:
      return {"ok": False, "error": str(e)}

  return helper


def divide_by_zero(x):
  return 10 / x


safe = pipe_safe(divide_by_zero, lambda n: n * 2)
print(safe(2))
print(safe(0))
