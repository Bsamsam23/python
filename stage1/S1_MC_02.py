# S1_MC_02.py
def run_command(cmd):
  match cmd:
    case "start":
      return "System starting..."
    case "stop":
      return "System stopping."
    case "status":
      return "System is running."
    case _:
      return "UNKNOWN_COMMAND"


print(run_command("start"))
print(run_command("reboot"))
