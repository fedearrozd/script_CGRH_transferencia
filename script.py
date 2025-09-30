import serial
import serial.tools.list_ports
import requests
import time

# Configuración de la URL de la API
API_URL = "https://centrohidrico.fedearroz.com.co/FCN.listen"

# Función para listar los puertos seriales disponibles que están conectados a algún dispositivo
def listar_puertos():
    puertos = serial.tools.list_ports.comports()
    puertos_con_dispositivo = [p.device for p in puertos if p.manufacturer]
    return puertos_con_dispositivo

# Función para enviar datos a la API usando POST
def enviar_a_api(mensaje):
    headers = {'Content-Type': 'application/json'}
    data = {
        "mensaje": mensaje,
        "timestamp": time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
    }
    
    try:
        response = requests.post(API_URL, json=data, headers=headers)
        
        if response.status_code == 200:
            print("Datos enviados exitosamente a la API.")
        else:
            print(f"Error al enviar datos: {response.status_code} - {response.text}")
    
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión con la API: {e}")

# Función para escuchar el puerto serial y enviar datos a la API
def escuchar_puerto(puerto):
    try:
        with serial.Serial(puerto, baudrate=9600, timeout=1) as ser:
            print(f"Escuchando en el puerto {puerto}...")

            while True:
                linea = ser.readline().decode('utf-8').strip()
                if linea:
                    print("Recibido:", linea)
                    
                    # Enviar el string a la API
                    enviar_a_api(linea)
                    
    except serial.SerialException as e:
        print(f"Error al abrir el puerto serial: {e}")

# Programa principal
def main():
    print("Detectando puertos USB disponibles...\n")
    puertos = listar_puertos()
    
    if not puertos:
        print("No se encontraron puertos USB disponibles con un dispositivo conectado.")
        return
    
    # Mostrar puertos disponibles
    for i, puerto in enumerate(puertos):
        print(f"{i+1}: {puerto}")
    
    # Seleccionar puerto
    seleccion = int(input("Seleccione el número de puerto USB al que está conectado el sistema Watchdog: ")) - 1
    puerto_seleccionado = puertos[seleccion]

    # Escuchar el puerto seleccionado y enviar datos a la API
    escuchar_puerto(puerto_seleccionado)

if __name__ == "__main__":
    main()
