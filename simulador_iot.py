import json
import time
import uuid
import random

from datetime import datetime, timezone

DEVICE_ID = "sensor-5600"

def gerar_evento():
    return {
        "event_id": str(uuid.uuid4()),
        "device_id": DEVICE_ID,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "temperatura_c": round(random.uniform(18.0, 42.0), 2),
        "umidade_pct": round(random.uniform(30.0, 85.0), 1)
    }

for _ in range(5):
    evento = gerar_evento()
    print(json.dumps(evento))
    time.sleep(1)
