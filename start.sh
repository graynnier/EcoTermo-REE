#!/bin/bash
echo " Preparando entorno EcoTermo-REE..."
mkdir -p mosquitto/config mosquitto/data nodered_data fuxa_data

# Copiar configuraciones respaldadas si no existen
[ -f scada/project.fuxap.db ] && cp -n scada/project.fuxap.db fuxa_data/
[ -f nodered_backup/flows.json ] && cp -n nodered_backup/flows*.json nodered_data/

# Generar archivo de contraseñas MQTT seguro
docker run --rm -v "$(pwd)/mosquitto/config:/mosquitto/config" eclipse-mosquitto:2 mosquitto_passwd -b -c /mosquitto/config/passwd termo_user termo_pass_segura
sudo chown 1883:1883 mosquitto/config/passwd 2>/dev/null || true
sudo chmod 640 mosquitto/config/passwd 2>/dev/null || true

# Levantar servicios
docker compose up -d
echo " ¡Listo! Abre el puerto 1881 para ver el SCADA FUXA."
