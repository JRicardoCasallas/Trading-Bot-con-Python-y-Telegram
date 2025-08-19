# 🤖 Trading Bot con Python y Telegram

Este proyecto es un bot que analiza los datos de una acción en **Yahoo Finance** y envía alertas de **compra** o **venta** a un chat de **Telegram** usando la API del bot.

## 🚀 Tecnologías utilizadas
- Python 3.10+
- Pandas
- yFinance
- python-telegram-bot
- Matplotlib (para gráficos opcionales)

## 📌 Instalación
Clona el repositorio y entra en la carpeta del proyecto:

```bash
git clone https://github.com/TU-USUARIO/trading-bot.git
cd trading-bot
```

Crea un entorno virtual (opcional pero recomendado):

```bash
python -m venv venv
source venv/bin/activate  # En Linux/Mac
venv\Scripts\activate     # En Windows
```

Instala las dependencias:

```bash
pip install -r requirements.txt
```

## ▶️ Ejecución
Ejecuta el bot con:

```bash
python trader_sys.py
```
🔹 Características principales

Obtiene datos de precios en intervalos configurables desde Yahoo Finance.

Calcula indicadores técnicos (SMA 20 y SMA 50).

Detecta señales de trading (cruce alcista = compra, cruce bajista = venta).

Envía notificaciones automáticas a un chat de Telegram.

Configuración sencilla mediante archivo .env.

Preparado para ejecutarse en un entorno virtual (venv).

🔹 Tecnologías utilizadas

Python 3

Pandas

yFinance

Requests

Python-dotenv

Telegram Bot API

🔹 Posibles mejoras futuras

Integración con más indicadores técnicos (RSI, MACD, Bollinger Bands).

Soporte para múltiples tickers en paralelo.

Panel web para visualizar las señales.

Ejecución automática de órdenes con brokers compatibles.

## 📊 Ejemplo de Señal
- 🟢 **COMPRA** cuando la media de 20 cruza hacia arriba la de 50.  
- 🔴 **VENTA** cuando la media de 20 cruza hacia abajo la de 50.  

## 📬 Autor
Creado por **Jose Ricardo** ✨ 
