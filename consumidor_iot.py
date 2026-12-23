import json
import uuid
import random
from datetime import datetime, timezone

DEVICE_ID = "sensor-5600"

eventos_processados = set()
eventos_invalidos = []
leituras_validas = []

def gerar_evento():
    return {
        "event_id": str(uuid.uuid4()),
        "device_id": DEVICE_ID,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "temperatura_c": round(random.uniform(18, 42), 2),
        "umidade_pct": round(random.uniform(30, 85), 1)
    }

def processar(evento):

    print("RECEBIDO:", json.dumps(evento))

    # Evitar duplicidade
    if evento["event_id"] in eventos_processados:
        print("DUPLICADO IGNORADO:", evento["event_id"])
        return

    # Validar evento
    if not (-10 <= evento["temperatura_c"] <= 60):
        eventos_invalidos.append(evento)
        print("EVENTO INVALIDO ISOLADO:", evento["event_id"])
        return

    eventos_processados.add(evento["event_id"])
    leituras_validas.append(evento)

    print("PROCESSADO:", evento["event_id"])


# Gerar 5 eventos válidos
eventos = [gerar_evento() for _ in range(5)]

# Criar duplicado do primeiro evento
duplicado = eventos[0].copy()

# Criar evento inválido
invalido = gerar_evento()
invalido["temperatura_c"] = 500

# Fluxo completo
fluxo = eventos + [duplicado, invalido]

for evento in fluxo:
    processar(evento)

print("\nRESUMO FINAL")
print("Eventos recebidos:", len(fluxo))
print("Eventos válidos processados:", len(leituras_validas))
print("Duplicados ignorados:", len(fluxo) - len(leituras_validas) - len(eventos_invalidos))
print("Eventos inválidos isolados:", len(eventos_invalidos))

# Salvar o resumo para disponibilização pela API
resumo = {
    "device_id": DEVICE_ID,
    "eventos_recebidos": len(fluxo),
    "eventos_processados": len(leituras_validas),
    "duplicados_ignorados": len(fluxo) - len(leituras_validas) - len(eventos_invalidos),
    "eventos_invalidos": len(eventos_invalidos)
}

with open("resumo_iot.json", "w", encoding="utf-8") as arquivo:
    json.dump(resumo, arquivo, indent=2, ensure_ascii=False)

print("\nResumo salvo em resumo_iot.json")
