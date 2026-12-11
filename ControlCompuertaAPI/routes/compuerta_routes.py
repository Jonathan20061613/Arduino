from fastapi import APIRouter
from controllers.compuerta_controller import CompuertaController
from services.arduino_service import ArduinoService

router = APIRouter(prefix="/api/compuerta", tags=["Compuerta"])
arduino_service = ArduinoService()
controller = CompuertaController(arduino_service)


@router.post("/abrir")
def abrir_compuerta() -> dict:
    return controller.abrir()


@router.post("/cerrar")
def cerrar_compuerta() -> dict:
    return controller.cerrar()


@router.get("/estado")
def consultar_estado() -> dict:
    return controller.obtener_estado()
