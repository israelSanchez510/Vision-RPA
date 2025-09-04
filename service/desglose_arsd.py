from utils.vision import VisionConnection
from utils.log_handler import LogHandler

class ARSDDesglosador:
    @staticmethod
    def Desglosar_ARSD(numero_cuenta, datos):
        """
        Función que desglosa el estado de cuenta ARSD desde VISION+.

        Parámetros:
        - numero_cuenta (str): número de cuenta a analizar
        - datos (DatosCuenta): objeto contenedor de acumulados y descripciones
        """
        fin = False
        renglon = 8  # Inicia donde empiezan las transacciones

        # 1. Lectura de encabezados
        date_stmt = VisionConnection.leer_vision(5, 37, 10)
        beg_bal = VisionConnection.leer_vision(19, 71, 10)
        end_bal = VisionConnection.leer_vision(22, 71, 10)
        ctr_stmt = VisionConnection.leer_vision(5, 69, 2)
        num_cta_vision = VisionConnection.leer_vision(3, 51, 19)
        bloqop = VisionConnection.leer_vision(8, 17, 1)
        bloqcob = VisionConnection.leer_vision(8, 19, 1)
        flp = VisionConnection.leer_vision(7, 37, 10)

        # 2. Guardar el número de estados de cuenta si es mayor al actual
        try:
            if float(ctr_stmt) > datos.num_edos_cta:
                datos.num_edos_cta = float(ctr_stmt)
                datos.desc2 = f"{datos.num_edos_cta}  Estados de cuenta"
        except Exception as e:
            LogHandler.escribir_log(numero_cuenta, f"⚠️ Error al actualizar num_edos_cta: {e}")

        # 3. Leer el saldo total navegando hacia adelante
        VisionConnection.escribir_tecla("<Enter>", esperar=True)
        total_bal = VisionConnection.leer_vision(13, 70, 11)
        VisionConnection.escribir_tecla("<Enter>", esperar=True)

        # 4. Registrar encabezado general en el log
        LogHandler.escribir_log(
            numero_cuenta,
            f"Fecha STMT: {date_stmt}",
            f"Beg Bal: {beg_bal}",
            f"End Bal: {end_bal}",
            f"Num Edo Cta: {ctr_stmt}",
            f"Saldo Total: {total_bal}",
            f"CUENTA VISION: {num_cta_vision}",
            f"BO: {bloqop}",
            f"BC: {bloqcob}",
            f"FLP: {flp}",
            "",
            ""
        )

        # 5. Procesamiento línea por línea de las transacciones
        while not fin:
            descripcion = VisionConnection.leer_vision(renglon, 3, 24).strip()

            if descripcion == "":
                # Si la descripción está vacía, asumimos fin de página o fin de transacciones
                fin = True
                break

            # Lectura de campos relevantes de la transacción
            fecha = VisionConnection.leer_vision(renglon, 27, 8)
            referencia = VisionConnection.leer_vision(renglon, 37, 9)
            cargo = VisionConnection.leer_vision(renglon, 47, 11)
            abono = VisionConnection.leer_vision(renglon, 59, 11)
            saldo = VisionConnection.leer_vision(renglon, 70, 11)

            # Registro de la transacción en el log
            LogHandler.escribir_log(
                numero_cuenta,
                f"{descripcion}",
                f"{fecha} | REF: {referencia} | CARGO: {cargo} | ABONO: {abono} | SALDO: {saldo}"
            )

            renglon += 1

            # Verificar si se terminó la página actual
            if renglon > 22:
                fin_trans = VisionConnection.leer_vision(23, 2, 27).strip()
                if fin_trans != "*** END OF TRANSACTIONS ***":
                    # Si no es el fin, navegamos a la siguiente página
                    VisionConnection.escribir_tecla("<Pf6>", esperar=True)
                    renglon = 8
                else:
                    # Fin definitivo de las transacciones
                    fin = True

        # 6. Cierre del proceso
        LogHandler.escribir_log(numero_cuenta, "==== Fin del desglose ARSD ====", "", "")
        VisionConnection.ir_a_pagina("03")  # Regresa a la pantalla principal