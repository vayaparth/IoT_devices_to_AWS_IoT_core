# AWS IoT Sensor Pipeline

## Overview
Simulates an industrial temperature sensor sending data to AWS IoT Core. Data is stored in DynamoDB.

## Architectural Pipeline
[Sensor Simulator]
       │
       ▼
   MQTT Publish
       │
       ▼
   AWS IoT Core
       │
       ▼
      Rule
       │
       ▼
    DynamoDB Table

## Features
- MQTT sensor simulation
- Secure connection via certificates
- IoT Core ->  DynamoDB
- Real-time data ingestion

## Setup
1. Install Python and `paho-mqtt`:
   ```bash
   pip install paho-mqtt
   ```
2. Add AWS IoT certificates under `certs/` (AmazonRootCA1.pem, device.pem.crt, private.pem.key).
3. Edit `sensor.py` with your IoT endpoint if different.
4. Run:
   ```bash
   python sensor.py
   ```


## Future Work
- Add Lambda processing
- Add dashboards via AWS QuickSight or Grafana
- Include edge anomaly detection
