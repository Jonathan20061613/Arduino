from contextlib import asynccontextmanager
from fastapi import FastAPI
from routes.compuerta_routes import arduino_service, router


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    arduino_service.cerrar()


app = FastAPI(title="Control Compuerta API", lifespan=lifespan)
app.include_router(router)
