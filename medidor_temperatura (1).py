#!/usr/bin/env python3
"""
Medidor de Temperatura com Raspberry Pi
Sensor: DHT11 ou DHT22
Biblioteca: Adafruit_DHT

Instalação das dependências:
    pip install Adafruit_DHT

Ou (Raspberry Pi OS mais recente):
    pip install adafruit-circuitpython-dht
    sudo apt-get install libgpiod2
"""

import Adafruit_DHT
import time
import datetime

# ─────────────────────────────────────────
#  CONFIGURAÇÕES — ajuste aqui se necessário
# ─────────────────────────────────────────
SENSOR = Adafruit_DHT.DHT11   # Troque por Adafruit_DHT.DHT22 se usar DHT22
PINO   = 4                    # GPIO 4 (pino físico 7 do Raspberry Pi)
INTERVALO = 2                 # Segundos entre cada leitura

# ─────────────────────────────────────────
#  FUNÇÕES AUXILIARES
# ─────────────────────────────────────────

def ler_sensor():
    """Lê umidade e temperatura do sensor DHT."""
    umidade, temperatura = Adafruit_DHT.read_retry(SENSOR, PINO)
    return temperatura, umidade


def formatar_leitura(temperatura, umidade):
    """Formata e exibe os dados no terminal."""
    agora = datetime.datetime.now().strftime("%H:%M:%S")

    if temperatura is not None and umidade is not None:
        print(f"[{agora}]  🌡  Temperatura: {temperatura:.1f} °C  |  💧 Umidade: {umidade:.1f} %")
    else:
        print(f"[{agora}]  ⚠  Falha na leitura — verifique o sensor e o cabo.")


def classificar_temperatura(temperatura):
    """Classifica o nível de temperatura e emite alerta simples."""
    if temperatura is None:
        return

    if temperatura < 10:
        status = "❄  FRIO"
    elif temperatura < 25:
        status = "✅  CONFORTÁVEL"
    elif temperatura < 35:
        status = "☀  QUENTE"
    else:
        status = "🔥  MUITO QUENTE — ATENÇÃO!"

    print(f"       Status: {status}")


# ─────────────────────────────────────────
#  PROGRAMA PRINCIPAL
# ─────────────────────────────────────────

def main():
    print("=" * 55)
    print("   MEDIDOR DE TEMPERATURA — RASPBERRY PI + DHT11")
    print("=" * 55)
    print(f"   Sensor : DHT11  |  GPIO : {PINO}  |  Intervalo : {INTERVALO}s")
    print("   Pressione Ctrl+C para encerrar.")
    print("=" * 55)
    print()

    try:
        while True:
            temperatura, umidade = ler_sensor()
            formatar_leitura(temperatura, umidade)
            classificar_temperatura(temperatura)
            print()
            time.sleep(INTERVALO)

    except KeyboardInterrupt:
        print("\n[INFO] Programa encerrado pelo usuário. Até logo!")


if __name__ == "__main__":
    main()
