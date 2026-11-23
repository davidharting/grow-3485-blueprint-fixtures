import time
from datetime import datetime, timezone

while True:
    print(f"worker heartbeat {datetime.now(timezone.utc).isoformat()}", flush=True)
    time.sleep(60)
