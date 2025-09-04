from utils.vision import VisionConnection as vision
from utils.log_handler import LogHandler
from utils.formatting import formato_monto
from service.desglose_arsd import ARSDDesglosador
from datetime import datetime


class ARSDRevisor:
    @staticmethod
    def revisar_arsd(numero_cuenta: str, fecha_ini: datetime, fecha_fin: datetime, datos):
        """
        Revisa los estados de cuenta ARSD dentro del rango de fechas especificado y llama al desglosador cuando aplique.

        Parámetros:
        - numero_cuenta (str): cuenta a revisar
        - fecha_ini (datetime): fecha límite superior (más reciente)
        - fecha_fin (datetime): fecha límite inferior (más antigua)
        - datos (DatosCuenta): objeto donde se guardan notas, acumulados y banderas
        """
        eje1 = 7   # fila inicial para los estados de cuenta
        eje2 = 5   # columna inicial

        # Limpiar pantalla y escribir el número de cuenta
        vision.limpiar()
        vision.escribe_vision(numero_cuenta, 4, 51)
        vision.escribir_tecla("<Enter>", esperar=True)

        # Registrar entrada inicial en el log
        LogHandler.escribir_log(numero_cuenta, "", "", "", "", "", "", "", "", "", "", "")

        # Bandera para saber si terminamos el análisis
        fin_programa = False
        datos.cta_erronea = False

        # Verificación de errores
        if vision.leer_vision(1, 63, 2) == "00":
            fin_programa = True
            datos.cta_erronea = True
            datos.nota = "Cuenta no existe"

        if vision.leer_vision(6, 6, 2) == "NO":
            fin_programa = True
            datos.nota = "Sin estados de cuenta"

        # Bucle para revisar todos los estados de cuenta
        while not fin_programa:
            fecha_stmt_str = vision.leer_vision(eje1, eje2, 10).strip()

            if fecha_stmt_str == "":
                # Si no hay más fechas visibles, terminamos
                fin_programa = True
            else:
                try:
                    fecha_stmt = datetime.strptime(fecha_stmt_str, "%d/%m/%Y")
                except ValueError:
                    datos.nota = f"Formato de fecha inválido: {fecha_stmt_str}"
                    break

                # Si la fecha del estado está dentro del rango, procesamos el estado
                if fecha_fin <= fecha_stmt <= fecha_ini:
                    # Marcar el estado con una X para seleccionarlo
                    vision.escribe_vision("X", eje1, eje2 - 2)
                    vision.escribir_tecla("<Enter>", esperar=True)

                    # Desglosar el contenido del estado
                    ARSDDesglosador.Desglosar_ARSD(numero_cuenta, datos)

                # Avanzar a la siguiente posición del estado de cuenta
                if eje2 == 70:
                    eje1 += 1
                    eje2 = 5
                else:
                    eje2 += 13

                # Si el estado ya es más antiguo que la fecha mínima deseada, terminamos
                if fecha_stmt < fecha_fin:
                    fin_programa = True
