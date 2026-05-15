from flask import Flask, render_template_string, redirect
import serial
import time

app = Flask(__name__)

# Troque COM3 pela porta correta do seu Arduino
arduino = serial.Serial('COM3', 9600)
time.sleep(2)

estado_led = "Desligado"

pagina = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Controle Industrial com Arduino</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #eef2f3;
            text-align: center;
            padding-top: 60px;
        }

        .painel {
            background-color: white;
            width: 480px;
            margin: auto;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 0 15px rgba(0,0,0,0.2);
        }

        h1 {
            color: #1f2933;
        }

        .status {
            font-size: 22px;
            margin: 20px;
            font-weight: bold;
            color: #333;
        }

        button {
            width: 170px;
            padding: 16px;
            margin: 10px;
            font-size: 18px;
            border: none;
            border-radius: 8px;
            color: white;
            cursor: pointer;
        }

        .ligar {
            background-color: #15803d;
        }

        .desligar {
            background-color: #b91c1c;
        }

        .info {
            margin-top: 25px;
            font-size: 14px;
            color: #555;
        }
    </style>
</head>

<body>
    <div class="painel">
        <h1>Painel de Controle</h1>
        <h2>Arduino - Saída Digital</h2>

        <p class="status">Estado do LED: {{ estado }}</p>

        <form action="/ligar" method="post">
            <button class="ligar" type="submit">Ligar Atuador</button>
        </form>

        <form action="/desligar" method="post">
            <button class="desligar" type="submit">Desligar Atuador</button>
        </form>

        <p class="info">
            Interface web enviando comandos reais para o Arduino via comunicação serial USB.
        </p>
    </div>
</body>
</html>
"""

@app.route("/")
def inicio():
    return render_template_string(pagina, estado=estado_led)

@app.route("/ligar", methods=["POST"])
def ligar():
    global estado_led
    arduino.write(b'1')
    estado_led = "Ligado"
    return redirect("/")

@app.route("/desligar", methods=["POST"])
def desligar():
    global estado_led
    arduino.write(b'0')
    estado_led = "Desligado"
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=False)