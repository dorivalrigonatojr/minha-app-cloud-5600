import json
import uuid
import random
from datetime import datetime, timezone

DEVICE_ID = "sensor-5600"

eventos_processados = set()
leituras_validas = []
dlq = []

acks = 0
duplicados = 0


def gerar_evento():
    return {
        "event_id": str(uuid.uuid4()),
        "device_id": DEVICE_ID,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "temperatura_c": round(random.uniform(18, 42), 2),
        "umidade_pct": round(random.uniform(30, 85), 1)
    }


def processar(evento):
    global acks, duplicados

    print("RECEBIDO:", json.dumps(evento))

    event_id = evento["event_id"]

    # 1. Idempotência
    if event_id in eventos_processados:
        duplicados += 1
        print("DUPLICADO IGNORADO:", event_id)
        acks += 1
        print("ACK DUPLICADO:", event_id)
        return

    # 2. Validação
    if not (-10 <= evento["temperatura_c"] <= 60):
        dlq.append(evento)
        print("ENVIADO PARA DLQ:", event_id)
        acks += 1
        print("ACK APOS DLQ:", event_id)
        return

    # 3. Processamento
    leituras_validas.append(evento)
    eventos_processados.add(event_id)

    print("PROCESSADO:", event_id)

    # ACK somente após o processamento
    acks += 1
    print("ACK PROCESSADO:", event_id)


# Gerar eventos
eventos = [gerar_evento() for _ in range(5)]

duplicado = eventos[0].copy()

invalido = gerar_evento()
invalido["temperatura_c"] = 500

fluxo = eventos + [duplicado, invalido]

for evento in fluxo:
    processar(evento)


print("\nRESUMO FINAL")
print("Eventos recebidos:", len(fluxo))
print("Eventos processados:", len(leituras_validas))
print("Duplicados ignorados:", duplicados)
print("Eventos na DLQ:", len(dlq))
print("ACKs enviados:", acks)


resumo = {
    "device_id": DEVICE_ID,
    "eventos_recebidos": len(fluxo),
    "eventos_processados": len(leituras_validas),
    "duplicados_ignorados": duplicados,
    "eventos_invalidos": len(dlq),
    "acks_enviados": acks
}

with open("resumo_iot.json", "w", encoding="utf-8") as arquivo:
    json.dump(resumo, arquivo, indent=2, ensure_ascii=False)

with open("dlq_iot.json", "w", encoding="utf-8") as arquivo:
    json.dump(dlq, arquivo, indent=2, ensure_ascii=False)

print("\nResumo salvo em resumo_iot.json")
print("DLQ simulada salva em dlq_iot.json")
