import paho.mqtt.client as mqtt
import ssl
import json
import random
import time

endpoint = "a3rkjjojkzew9c-ats.iot.eu-central-1.amazonaws.com"
port = 8883
topic = "factory/line1/temperature"

client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)

client.tls_set(
    ca_certs="certs/AmazonRootCA1.pem",
    certfile="certs/device.pem.crt",
    keyfile="certs/private.pem.key"
)

client.connect(endpoint, port)

while True:
    temperature = round(random.uniform(20,30),2)

    payload = {
        "device_id": "sensor_1",
        "temperature": temperature,
        "timestamp": int(time.time())
    }

    client.publish(topic, json.dumps(payload))

    print("Sent:", payload)

    time.sleep(5)