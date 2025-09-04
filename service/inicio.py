from utils.vision import VisionConnection
from utils.log_handler import LogHandler
from service.revisar_arsd import ARSDRevisor
from model.datos_cuenta import DatosCuenta
import pandas as pd


def inicio():
    # 1. Variables globales
    cont_log = 1
    cont_batch = 1

    # 2. Limpiar log Excel (puedes guardarlo si es necesario)
    print("🧼 Limpiando contenido anterior del log...")
    log_file_path = "output/log.csv"
    pd.DataFrame().to_csv(log_file_path, index=False)  # Borra el contenido del log (puedes modificar ruta)

    # 3. Crear instancia de datos
    datos = DatosCuenta()
    datos.limpiar()

    # 4. Conectar a Vision
    print("🔌 Intentando conectar a VISION...")
    VisionConnection.conecta_vision()

    if VisionConnection.BandVISIONAct:
        print("📄 Iniciando análisis de cuentas...")

        # 5. Leer cuentas desde Excel
        df = pd.read_excel("input/cuentas.xlsx", sheet_name="CUENTAS")
        fecha_ini = pd.to_datetime(pd.read_excel("input/cuentas.xlsx", sheet_name="INGRESAR DATOS").iloc[4, 0])
        fecha_fin = pd.to_datetime(pd.read_excel("input/cuentas.xlsx", sheet_name="INGRESAR DATOS").iloc[4, 1])

        for index, row in df.iterrows():
            cuenta = str(row["CUENTA"]).strip()
            if cuenta:
                print(f"🔍 Procesando cuenta: {cuenta}")
                datos.limpiar()
                VisionConnection.limpiar_pantallas()
                VisionConnection.ir_a_pantalla("ARSD")

                ARSDRevisor.revisar_arsd(cuenta, fecha_ini, fecha_fin, datos)

                LogHandler.escribir_log(cuenta, "-----", "-----", "-----", "-----", "-----", "-----", "-----", "-----", "-----", "-----", "-----")

                if not datos.cta_erronea:
                    VisionConnection.escribir_tecla("<Clear>", esperar=True)
            else:
                break

    else:
        print("❌ No se pudo conectar a Vision. Fin del programa.")