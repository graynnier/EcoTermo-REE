import os, time, json
import paho.mqtt.client as mqtt

BROKER = os.getenv("MQTT_BROKER", "broker_mqtt")
USER = os.getenv("MTTT_USER", "termo_user")
PASS = os.getenv("MQTT_PASS", "termo_pass_segura")

estado = {
    "temp_agua_c": 38.5,
    "resistencia_on": False,
    "paro_fisico": False,
    "potencia_w": 0,
    "energia_kwh": 0.0
}

def on_connect(client, userdata, flags, rc):
    print("Termo conectado al broker MQTT seguro")
    client.subscribe("ecotermo/termo01/comando")

def on_message(client, userdata, msg):
    try:
        cmd = json.loads(msg.payload.decode())
        if "paro_fisico" in cmd:
            estado["paro_fisico"] = bool(cmd["paro_fisico"])
        if "encender" in cmd:
            if estado["paro_fisico"] or estado["temp_agua_c"] >= 65.0:
                estado["resistencia_on"] = False
            else:
                estado["resistencia_on"] = bool(cmd["encender"])
    except Exception as e:
        print("Error comando", e)

client = mqtt.Client()
client.username_pw_set(USER, PASS)
client.on_connect = on_connect
client.on_message = on_message

while True:
    try:
        client.connect(BROKER, 1883, 60)
        break
    except Exception:
        print("Esperando broker MQTT...")
        time.sleep(2)

client.loop_start()

while True:
    if estado["paro_fisico"] or estado["temp_agua_c"] >= 65.0:
        estado["resistencia_on"] = False

    if estado["resistencia_on"]:
        estado["temp_agua_c"] = round(min(65.0, estado["temp_agua_c"] + 0.35), 2)
        estado["potencia_w"] = 2000
        estado["energia_kwh"] = round(estado["energia_kwh"] + (2.0 / 60.0), 4)
    else:
        estado["temp_agua_c"] = round(max(18.0, estado["temp_agua_c"] - 0.05), 2)
        estado["potencia_w"] = 0

    client.publish("ecotermo/termo01/telemetria", json.dumps(estado))
    print("Telemetria:", estado)
    time.sleep(3)
