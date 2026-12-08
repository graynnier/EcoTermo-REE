# EcoTermo-REE — Control Inteligente de Termo Eléctrico Residencial

Sistema domótico de gestión energética para el hogar que optimiza el calentamiento de un termo eléctrico de agua caliente sanitaria (ACS), aprovechando automáticamente las horas más baratas del día según la tarifa regulada española (**PVPC 2.0TD** de **Red Eléctrica de España**).

## Características Principales (Etapa 1 — Uso Residencial)
* **Ahorro Automático en Factura:** Consulta diariamente los precios horarios reales desde `apidatos.ree.es` y programa el calentamiento únicamente en las horas más económicas del día.
* **Panel de Control Visual (FUXA HMI):** Interfaz intuitiva para móvil u ordenador con temperatura del agua en tiempo real, precio actual en €/kWh, selector **Auto / Manual**, encendido manual (**Start / Stop**), corte de seguridad (**Emergency Stop**) y gráfica de evolución térmica.
* **Controlador Lógico (Node-RED):** Gestiona los horarios valle, la temperatura consigna y las protecciones de seguridad.
* **Comunicación Segura (Mosquitto MQTT):** Mensajería autenticada entre el nodo del termo y el panel de control.
* **Simulador Térmico Integrado (Python):** Permite probar toda la lógica y la interfaz en la nube antes de conectar el hardware físico en casa (ESP32).

## Cómo probarlo en 1 minuto (GitHub Codespaces o Docker local)
1. Abre este repositorio en **GitHub Codespaces** (o clónalo en un equipo con Docker).
2. Ejecuta el script de arranque automático en la terminal:
   ```bash
   ./start.sh
   ```
3. Abre el puerto **`1881`** en tu navegador para interactuar con el panel de control del termo.

## Nota al probar la gráfica de precios 24h en tu propio entorno
* **En GitHub Codespaces:** Asegúrate de marcar los puertos **`1880`** y **`1881`** como **Públicos** en la pestaña *Puertos*. Si el recuadro inferior de la gráfica de barras no carga automáticamente, entra al editor de FUXA (`☰ > Editor`), haz doble clic en el recuadro inferior (`Iframe`) y actualiza la URL con la dirección pública de tu puerto **`1880`** terminada en `/grafica-ree`.
* **En Docker local (PC):** Cambia la URL de ese mismo `Iframe` a `http://localhost:1880/grafica-ree`.
