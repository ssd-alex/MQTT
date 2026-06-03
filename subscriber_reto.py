import json
import paho.mqtt.client as mqtt
from pydantic import BaseModel, Field, ValidationError
from datetime import datetime

# Definición del esquema de validación con Pydantic
class LecturaSensor(BaseModel):
    sensor_id: int
    timestamp: float
    valor: float = Field(..., ge=-50.0, le=100.0) # Límites físicos aceptables
    unidad: str

BROKER = "broker.hivemq.com"
PUERTO = 1883
TOPICO_WILDCARD = "unmsm/callao/camara/+/telemetria"

def on_connect(client, userdata, flags, rc, properties):
    if rc == 0:
        print("Conectado exitosamente al Broker MQTT")
        client.subscribe(TOPICO_WILDCARD)
        print(f"Suscrito a: {TOPICO_WILDCARD}")
    else:
        print(f"Error de conexión. Código: {rc}")

def on_message(client, userdata, msg):
    raw_payload = msg.payload.decode()
    
    # Extraer el identificador de la cámara desde el tópico
    tokens = msg.topic.split('/')
    id_camara = tokens[3] if len(tokens) >= 4 else "Desconocida"

    try:
        # Validación estructural de los datos entrantes
        datos_json = json.loads(raw_payload)
        lectura = LecturaSensor(**datos_json)
        
        print(f"\n[SUBSCRIBER] Mensaje recibido en: {msg.topic}")
        print(f"-> ID Sensor: {lectura.sensor_id} | Temperatura: {lectura.valor} {lectura.unidad}")
        
        # Evaluar pérdida de cadena de frío (Umbral crítico: > 5.0°C)
        if lectura.valor > 5.0:
            print(f"   [ALERTA] Pérdida de cadena de frío en la Cámara: {id_camara}")

    except (json.JSONDecodeError, ValidationError) as e:
        # Aislamiento de fallas y registro persistente en log_errores.txt
        registro_tiempo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        error_msg = f"[{registro_tiempo}] [ERROR VALIDACIÓN] Cámara: {id_camara} | Detalle: {str(e)} | Payload: {raw_payload}\n"
        
        print(f"\n[SISTEMA] Datos corruptos detectados en Cámara {id_camara}. Registrando en log.")
        
        with open("log_errores.txt", "a", encoding="utf-8") as archivo_log:
            archivo_log.write(error_msg)

def main():
    cliente = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
    cliente.on_connect = on_connect
    cliente.on_message = on_message
    
    cliente.connect(BROKER, PUERTO, 60)
    
    try:
        cliente.loop_forever()
    except KeyboardInterrupt:
        print("\nDeteniendo suscriptor...")
    finally:
        cliente.disconnect()

if __name__ == "__main__":
    main()