from utils.vision import VisionConnection as vision
from utils.log_handler import LogHandler
from service.revisar_arsd import ARSDRevisor
from model.datos_cuenta import DatosCuenta
from datetime import datetime
import pandas as pd


def analizar_cuentas(excel_path: str):
    """
    Función que analiza múltiples cuentas desde un archivo Excel y las procesa en VISION.

    Parámetros:
    - excel_path (str): Ruta al archivo Excel que contiene las cuentas en la columna C.
    """
    # Cargar archivo Excel
    df = pd.read_excel(excel_path, sheet_name="INGRESAR DATOS")
    cuentas = df["C"].dropna().tolist()  # Columna C, asumiendo que es donde están las cuentas

    vision.limpiar_pantallas()         # Limpiamos la pantalla
    vision.ir_a_pantalla("ARSD")       # Vamos a la pantalla ARSD

    for cuenta in cuentas:
        numero_cuenta = str(cuenta).strip()
        if numero_cuenta == "":
            break  # Fin de las cuentas

        datos = DatosCuenta()  # Reinicia estructura de datos por cuenta

        fecha_ini = pd.to_datetime(df.loc[4, 'A'])  # A5
        fecha_fin = pd.to_datetime(df.loc[4, 'B'])  # B5

        # Procesar cuenta
        ARSDRevisor.revisar_arsd(numero_cuenta, fecha_ini, fecha_fin, datos)

        # Línea separadora en el log
        LogHandler.escribir_log(
            "-----", "-----", "-----", "-----", "-----", "-----",
            "-----", "-----", "-----", "-----", "-----", "-----"
        )

        # Si la cuenta es válida, limpiamos la pantalla
        if not datos.cta_erronea:
            vision.escribir_tecla("<Clear>", esperar=True)
