import pyfirmata

# Porta do Arduino
# No Windows geralmente é COM3, COM4 ou COM5

PORTA = 'COM3'


class Arduino:
    _instance = None

    def __new__(cls):
        """
        Singleton:
        Garante que exista apenas uma conexão com o Arduino.
        Isso evita tentar abrir a porta COM várias vezes.
        """
        if cls._instance is None:
            cls._instance = super(Arduino, cls).__new__(cls)
            cls._instance.conectado = False
            cls._instance.board = None
            cls._instance.conectar()
        return cls._instance

    def conectar(self):
        """
        Tenta conectar no Arduino.
        Se não encontrar o Arduino, o sistema continua funcionando em modo simulado.
        """
        try:
            self.board = pyfirmata.Arduino(PORTA)
            self.conectado = True
            print(f"Arduino conectado na porta {PORTA}")

        except Exception as erro:
            self.conectado = False
            self.board = None
            print("Arduino não conectado. Rodando em modo simulado.")
            print("Erro:", erro)

    def digitalWrite(self, pin, value):
        """
        Escreve um valor digital em um pino do Arduino.

        pin: número do pino digital
        value: 1 para ligar, 0 para desligar
        """
        if self.conectado and self.board:
            self.board.digital[pin].mode = pyfirmata.OUTPUT
            self.board.digital[pin].write(value)
        else:
            print(f" Pino {pin} recebeu valor {value}")