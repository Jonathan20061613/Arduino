import time
import serial
from config.settings import PUERTO, TIMEOUT, VELOCIDAD


class ArduinoService:
    def __init__(self) -> None:
        self._conexion: serial.Serial | None = None

    def _asegurar_conexion(self) -> serial.Serial:
        if self._conexion is None or not self._conexion.is_open:
            self._conexion = serial.Serial(PUERTO, VELOCIDAD, timeout=TIMEOUT)
            time.sleep(2)
        return self._conexion

    def enviar_comando(self, comando: bytes) -> str:
        conexion = self._asegurar_conexion()
        conexion.reset_input_buffer()
        conexion.write(comando)
        return conexion.readline().decode(errors="replace").strip()

    def cerrar(self) -> None:
        if self._conexion is not None and self._conexion.is_open:
            self._conexion.close()
