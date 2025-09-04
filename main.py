import win32com.client

from controller.excel_controller import ExcelController
from utils.log_handler import LogHandler
import subprocess
import os
import pyautogui
import time
from utils.vision import VisionConnection

def main():
    # Ruta del archivo .edp
    archivo = r"C:\Users\Israelsa\Desktop\Vision\Vision_Productivo.edp"

    # Abrir el archivo con el programa predeterminado en Windows
    subprocess.Popen([archivo], shell=True)

    # 2. Esperar unos segundos para que aparezca la ventana
    time.sleep(2)  # ajusta el tiempo según tu PC

    # 3. Presionar TAB una vez (para ir al botón "Continuar") y luego ENTER
    pyautogui.press('tab')
    pyautogui.press('enter')

    time.sleep(15)  # ajusta el tiempo según tu PC

    # Intentamos conectar a VISION
    VisionConnection.conecta_vision()

    ExtraSystem = win32com.client.Dispatch("Extra.System")
    ESess = ExtraSystem.ActiveSession


    # Verificamos si la conexión fue exitosa
    if VisionConnection.BandVISIONAct:
        print("Conexión exitosa. Enviando comandos...")

        VisionConnection.login()
        time.sleep(5)  # ajusta el tiempo según tu PC

        carpeta_excel = r"C:\excel"
        ExcelController.procesar_carpeta(carpeta_excel)
        #time.sleep(5)  # ajusta el tiempo según tu PC
        #VisionConnection.regresarARTD()

        # Ejecutamos la función para limpiar campos en la pantalla
        #VisionConnection.limpiar()

        # Intentamos navegar a la página "03" (debe ser válida en tu entorno VISION)
        #VisionConnection.ir_a_pagina("03")

        #LogHandler.escribir_log("valor1", "valor2", "valor3", "valor4", "valor5", "valor6", "valor7", "valor8", "valor9", "valor10", "valor11", "valor12")
        VisionConnection.cerrar_vision_app()
    else:
        # Si no hay conexión, informamos el error
        print("No se pudo conectar a VISION")

# Punto de entrada principal del script
if __name__ == "__main__":
    main()