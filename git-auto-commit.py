import subprocess
from datetime import datetime
msg = f"auto: update {datetime.now().isoformat()}"
subprocess.run(["git", "add", "."])
subprocess.run(["git", "commit", "-m", msg])
