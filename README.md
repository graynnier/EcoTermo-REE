# EcoTermo-REE — Control SCADA Autónomo de Termo Eléctrico con Precios PVPC

Sistema de control y supervisión industrial (SCADA) que optimiza el calentamiento de un termo eléctrico consultando en tiempo real los precios horarios del mercado regulado español (**Red Eléctrica de España - `apidatos.ree.es`**).

## Arquitectura del Sistema
* **Broker MQTT (Mosquitto 2):** Comunicación autenticada entre sensores/actuadores y el controlador.
* **Motor Lógico (Node-RED):** Descarga diaria de precios PVPC 2.0TD, selección automática de las horas más económicas y máquina de estados con prioridad de seguridad.
* **SCADA / HMI (FUXA):** Panel de operador con medidor térmico en tiempo real, precio horario actual, selector **Auto / Manual**, mando **Start / Stop**, **Parada de Emergencia** y gráfica de tendencia.
* **Simulador Térmico (Python):** Emulación física del depósito de agua, resistencia calefactora (2000 W) y protecciones locales.

## Arranque rápido (1 comando)
```bash
./start.sh
```
Luego abre el puerto **`1881`** en tu navegador para acceder al panel SCADA.
