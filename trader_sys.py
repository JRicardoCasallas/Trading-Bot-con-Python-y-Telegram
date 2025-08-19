import pandas as pd
import time
import telegram
import yfinance as yf

# === CONFIGURACIONES ===
TICKER = "IBM"          # Acción a analizar
INTERVALO = "15m"       # Intervalo de velas: 1m, 5m, 15m, 30m, 1h, 1d, etc.
TOKEN_TELEGRAM = "7551322075:AAFBWvG63yn72VEMr3JyGyu3veh_YuaPSjw"   # Token de tu bot
CHAT_ID = "7024285787"  # Chat ID donde enviará las alertas

# Crear objeto del bot de Telegram
bot = telegram.Bot(token=TOKEN_TELEGRAM)

# === FUNCIONES ===
def obtener_datos_yf(ticker=TICKER, intervalo=INTERVALO):
    try:
        df = yf.download(ticker, period="5d", interval=intervalo)
        if df.empty:
            print("⚠ No se obtuvieron datos de Yahoo Finance")
            return None
        df = df[["Open", "High", "Low", "Close", "Volume"]]
        return df
    except Exception as e:
        print(f"⚠ Error al obtener datos: {e}")
        return None

def generar_senal(df):
    # Promedios móviles simples
    df["SMA_20"] = df["Close"].rolling(20).mean()
    df["SMA_50"] = df["Close"].rolling(50).mean()

    # Extraer valores escalares en vez de series
    ultima_SMA20 = df["SMA_20"].iloc[-1]
    ultima_SMA50 = df["SMA_50"].iloc[-1]
    penultima_SMA20 = df["SMA_20"].iloc[-2]
    penultima_SMA50 = df["SMA_50"].iloc[-2]

    # Si aún no hay suficientes datos para SMA, evitamos error
    if pd.isna(ultima_SMA20) or pd.isna(ultima_SMA50) or pd.isna(penultima_SMA20) or pd.isna(penultima_SMA50):
        return None

    # Señal de COMPRA
    if penultima_SMA20 < penultima_SMA50 and ultima_SMA20 > ultima_SMA50:
        return "COMPRA"
    # Señal de VENTA
    elif penultima_SMA20 > penultima_SMA50 and ultima_SMA20 < ultima_SMA50:
        return "VENTA"
    else:
        return None

def enviar_alerta(mensaje):
    bot.send_message(chat_id=CHAT_ID, text=mensaje)

# === LOOP PRINCIPAL ===
if __name__ == "__main__":
    # ✅ Mensaje de prueba al iniciar el bot
    enviar_alerta("🚀 Bot iniciado: conectado correctamente a Telegram ✅")

    while True:
        df = obtener_datos_yf()
        if df is not None:
            senal = generar_senal(df)

            # 📌 Precio actual de IBM (último valor del DataFrame)
            precio_actual = df["Close"].iloc[-1]

            if senal == "COMPRA":
                mensaje = f"🟢 COMPRA Ricardo: Señal detectada en IBM\n💵 Precio actual: {precio_actual:.2f} USD"
                enviar_alerta(mensaje)
                print(mensaje)

            elif senal == "VENTA":
                mensaje = f"🔴 VENTA Ricardo: Señal detectada en IBM\n💵 Precio actual: {precio_actual:.2f} USD"
                enviar_alerta(mensaje)
                print(mensaje)

            else:
                print("Sin señal, esperando...")

        # Espera 1 minuto antes de volver a consultar
        time.sleep(60)


