import time
import serial

PUERTO = "COM10"
VELOCIDAD = 9600

arduino = None

try:
    arduino = serial.Serial(PUERTO, VELOCIDAD, timeout=2)

    time.sleep(2)

    print("\n==============================")
    print("     CONTROL DE COMPUERTA")
    print("==============================")
    print("  a = ABRIR COMPUERTA")
    print("  c = CERRAR COMPUERTA")
    print("  q = SALIR")
    print("==============================")

    while True:
        tecla = input("\nIngrese una opcion: ").lower().strip()
        if tecla == "a":
            arduino.write(b"a")
            respuesta = arduino.readline().decode(errors="replace").strip()
            print("ORDEN: ABRIR")
            print("ARDUINO:", respuesta)
        elif tecla == "c":
            arduino.write(b"c")
            respuesta = arduino.readline().decode(errors="replace").strip()
            print("ORDEN: CERRAR")
            print("ARDUINO:", respuesta)
        elif tecla == "q":
            print("Finalizando programa...")
            break
        else:
            print("Opcion incorrecta. Use a, c o q.")

except serial.SerialException as error:
    print("Error de conexion con Arduino:")
    print(error)
except KeyboardInterrupt:
    print("\nPrograma interrumpido por el usuario.")
finally:
    if arduino is not None and arduino.is_open:
        arduino.close()
        print("Conexion serial cerrada.")