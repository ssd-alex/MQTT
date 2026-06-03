import time
import random
import json
import paho.mqtt.client as mqtt

# Configuración del Broker Público
BROKER = "broker.hivemq.com"
PUERTO = 1883

def conectar_mqtt():
    # Inicializar cliente MQTT utilizando la API v2
    client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
    print(f"Conectando al broker {BROKER}...")
    client.connect(BROKER, PUERTO, 60)
    return client

def main():
    cliente = conectar_mqtt()
    cliente.loop_start()
    
    camaras = ["camara_01", "camara_02"]
    iteracion = 0

    try:
        while True:
            for id_camara in camaras:
                iteracion += 1
                topico_dinamico = f"unmsm/callao/camara/{id_camara}/telemetria"
                
                # Simulación de estados: normales, alertas y fallas
                if iteracion % 7 == 0:
                    # Falla de rango: valor fuera de límites físicos
                    temperatura = 150.0
                elif iteracion % 11 == 0:
                    # Falla de tipo: inyección de String en vez de Float
                    temperatura = "ERROR_ANOMALO"
                elif iteracion % 4 == 0:
                    # Alerta: supera el umbral de 5.0°C sin romper el esquema físico
                    temperatura = round(random.uniform(5.1, 12.0), 2)
                else:
                    # Escenario Normal: cadena de frío óptima
                    temperatura = round(random.uniform(-5.0, 4.9), 2)

                datos_sensor = {
                    "sensor_id": random.randint(100, 999),
                    "timestamp": time.time(),
                    "valor": temperatura,
                    "unidad": "Celsius"
                }

                mensaje = json.dumps(datos_sensor)
                info = cliente.publish(topico_dinamico, mensaje, qos=1)
                info.wait_for_publish()
                
                print(f"[PUBLISHER] Enviado a {topico_dinamico}: {mensaje}")
                time.sleep(1.5)

    except KeyboardInterrupt:
        print("\nDeteniendo publicador...")
    finally:
        cliente.loop_stop()
        cliente.disconnect()

if __name__ == "__main__":
    main()