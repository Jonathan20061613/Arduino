import serial
from services.arduino_service import ArduinoService


class CompuertaController:
    def __init__(self, arduino_service: ArduinoService) -> None:
        self._arduino = arduino_service
        self._estado = "CERRADA"
        self._angulo = 0

    def abrir(self) -> dict:
        try:
            self._arduino.enviar_comando(b"a")
            self._estado = "ABIERTA"
            self._angulo = 90
            return {
                "status": True,
                "mensaje": "Orden de apertura enviada",
                "data": {
                    "estado": self._estado,
                    "angulo": self._angulo,
                },
                "error": None,
            }
        except serial.SerialException as exc:
            return {
                "status": False,
                "mensaje": "No se pudo enviar la orden de apertura",
                "data": None,
                "error": str(exc),
            }

    def cerrar(self) -> dict:
        try:
            self._arduino.enviar_comando(b"c")
            self._estado = "CERRADA"
            self._angulo = 0
            return {
                "status": True,
                "mensaje": "Orden de cierre enviada",
                "data": {
                    "estado": self._estado,
                    "angulo": self._angulo,
                },
                "error": None,
            }
        except serial.SerialException as exc:
            return {
                "status": False,
                "mensaje": "No se pudo enviar la orden de cierre",
                "data": None,
                "error": str(exc),
            }

    def obtener_estado(self) -> dict:
        return {
            "status": True,
            "mensaje": "Ultimo estado registrado por la API",
            "data": {
                "estado": self._estado,
                "angulo": self._angulo,
            },
            "error": None,
        }
