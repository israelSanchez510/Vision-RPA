import threading

import win32com.client as win32
import os
import pyautogui
import time
import pygetwindow as gw

from utils.vision import VisionConnection


class ExcelService:
    def __init__(self, carpeta: str, nombre_macro: str):
        self.carpeta = carpeta
        self.nombre_macro = nombre_macro

    def responder_inputbox(self, valor="3"):
        print(f"Antes del tiempo")
        time.sleep(3)  # espera a que aparezca el InputBox
        print(f"Despues del tiempo")
        pyautogui.typewrite(str(valor))
        print(f"Puse {valor}")
        pyautogui.press("enter")
        print(f"Enter")

    def aceptar_msgbox(self):
        print("⏳ Esperando MsgBox...")
        while True:
            time.sleep(1.5)
            # Buscar ventana de Excel con título de proceso finalizado
            ventanas = [w for w in gw.getAllTitles() if "Proceso Finalizado" in w]
            if ventanas:
                print(f"📌 Detectada ventana: {ventanas[0]}")
                pyautogui.press("enter")
                time.sleep(2)
                pyautogui.press("enter")
                print("✅ MsgBox cerrado")
                break

    def ejecutar_macro_en_archivos(self, argumento="3"):
        excel = win32.Dispatch("Excel.Application")
        excel.Visible = True  # 🔹 ponlo en True para ver qué pasa

        for archivo in os.listdir(self.carpeta):
            if archivo.endswith(".xlsm"):
                ruta_completa = os.path.join(self.carpeta, archivo)
                print(f"🔄 Procesando: {ruta_completa}")

                wb = excel.Workbooks.Open(ruta_completa)
                print(f"Este punto 1")
                try:
                    threading.Thread(target=self.responder_inputbox, args=(argumento,)).start()
                    # Lanzar hilo para cerrar el MsgBox final cuando aparezca
                    threading.Thread(target=self.aceptar_msgbox).start()
                    # Ejecuta macro (sin argumentos, porque usa InputBox)
                    print(f"Este punto 2")
                    print("▶️ Llamando macro...")
                    excel.Application.Run(self.nombre_macro)
                    print("✅ Macro terminó")
                    print(f"Este punto 3")

                    # 🔹 esperar un poco a que aparezca el InputBox

                    print(f"✅ Macro ejecutado en {archivo}")
                except Exception as e:
                    print(f"❌ Error en {archivo}: {e}")
                finally:
                    wb.Save()
                    wb.Close()
                    # ✅ Regresar a pantalla ARTD después de procesar cada archivo
                    try:
                        time.sleep(3)  # ajusta el tiempo según tu PC
                        VisionConnection.regresarARTD()
                        print("🔁 Se regresó a ARTD exitosamente.")
                    except Exception as e:
                        print(f"⚠️ Error al regresar a ARTD: {e}")

        excel.Quit()
        print("🎉 Proceso terminado")
