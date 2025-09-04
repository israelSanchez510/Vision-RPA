# utils/vision.py

import win32com.client
import subprocess
import time


class VisionConnection:
    # Variables de clase (como si fueran "globales" dentro de esta clase)
    ExtraSystem = None  # Objeto para manipular VISION
    ESess = None  # Sesión activa de VISION
    BandVISIONAct = False  # Bandera para saber si VISION está disponible

    @classmethod
    def abrir_vision_app(cls):
        """
        Abre VISION+ automáticamente usando el archivo .edp
        (ajusta la ruta si es distinta en tu entorno).
        """
        ruta_edp = r"C:\Users\Israelsa\Desktop\Vision\Vision_Productivo.edp"
        try:
            cls.vision_process = subprocess.Popen([ruta_edp], shell=True)
            print("⏳ Abriendo VISION...")
            time.sleep(10)  # Espera unos segundos para que cargue la app
        except Exception as e:
            print("❌ Error al abrir VISION:", e)

    @classmethod
    def conecta_vision(cls):
        """
        Intenta conectar con el sistema VISION+ a través del componente EXTRA.
        Si la conexión y la sesión están activas, establece los objetos de sesión.
        """
        try:
            cls.ExtraSystem = win32com.client.Dispatch("Extra.System")
            cls.ESess = cls.ExtraSystem.ActiveSession
            sessions = cls.ExtraSystem.Sessions
            print(f"🔍 Total sesiones encontradas: {sessions.Count}")
            cls.BandVISIONAct = True
            print("✅ Conectado a VISION correctamente")
        except Exception as e:
            cls.BandVISIONAct = False
            print("❌ Error al conectar a VISION:", e)
        print("GetString:", cls.ESess.Screen.GetString)
        print("Tipo de GetString:", type(cls.ESess.Screen.GetString))

    @classmethod
    def login(cls):
        """
        Pasos para el login entrando a vision y metiendo datos
        """

        texto = cls.ESess.Screen.GetString.strip()  # sin argumentos ni paréntesis
        print(f"Texto (GetString): {texto}")
        # Copiar texto desde 18/63 hasta 18/70
        cls.ESess.Screen.MoveTo(18, 63)

        texto = cls.leer_texto(18, 63, 8)
        print(f"Texto copiado: {texto}")

        # Mover cursor a 22/41
        cls.ESess.Screen.MoveTo(22, 41)

        # Pegar texto
        cls.ESess.Screen.SendKeys(texto.lower())

        # Envía la tecla Enter para confirmar o avanzar
        cls.ESess.Screen.SendKeys("<Enter>")

        time.sleep(1)  # ajusta el tiempo según tu PC

        # Mover cursor a 10/26
        cls.ESess.Screen.MoveTo(10, 26)

        # cls.ESess.Screen.SendKeys("M0004MAZ")
        cls.ESess.Screen.SendKeys("M0003MIB")

        # Mover cursor a 11/26
        cls.ESess.Screen.MoveTo(11, 26)

        # cls.ESess.Screen.SendKeys("VERDE20")
        cls.ESess.Screen.SendKeys("ALGAR25")

        # Envía la tecla Enter para confirmar o avanzar
        cls.ESess.Screen.SendKeys("<Enter>")

        time.sleep(3)  # ajusta el tiempo según tu PC

        texto2 = cls.leer_texto(23, 12, 44)

        if "You are already signed on at another terminal" in texto2:
            print(f"El usuario se encuentra logueado en otra maquina")
            raise Exception("El usuario se encuentra logueado en otra maquina")

        else:

            cls.ESess.Screen.SendKeys("ASRS")

            cls.ESess.Screen.SendKeys("<Enter>")

            time.sleep(1)  # ajusta el tiempo según tu PC

            cls.ESess.Screen.SendKeys("A")

            cls.ESess.Screen.SendKeys("<Enter>")

            time.sleep(1)  # ajusta el tiempo según tu PC

            cls.ESess.Screen.SendKeys("ARTD")

            cls.ESess.Screen.SendKeys("<Enter>")

            time.sleep(1)  # ajusta el tiempo según tu PC

    @classmethod
    def regresarARTD(cls):
        time.sleep(2)  # ajusta el tiempo según tu PC

        # Mover cursor a 11/26
        cls.ESess.Screen.MoveTo(1, 9)

        time.sleep(2)  # ajusta el tiempo según tu PC

        cls.ESess.Screen.SendKeys("ARTD")

        cls.ESess.Screen.SendKeys("<Enter>")

        time.sleep(1)  # ajusta el tiempo según tu PC

    @classmethod
    def limpiar(cls):
        """
        Limpia campos específicos en la pantalla de VISION+.
        Equivale a borrar dos campos usando <EraseEOF>.
        """
        if cls.ESess:
            print("🧹 Limpiando pantalla...")
            cls.ESess.Screen.MoveTo(4, 22)
            # Borra desde la posición actual del cursor hasta el final del campo
            cls.ESess.Screen.SendKeys("<EraseEOF>")
            cls.ESess.Screen.MoveTo(4, 51)
            cls.ESess.Screen.SendKeys("<EraseEOF>")

    @classmethod
    def ir_a_pagina(cls, pagina: str):
        """
        Navega a una página específica dentro de VISION+
        escribiendo en la posición (1,63) y presionando <Enter>.
        """
        if cls.ESess:
            print(f"🧭 Intentando ir a la página '{pagina}'...")
            cls.ESess.Screen.MoveTo(1, 63)
            cls.ESess.Screen.SendKeys(pagina)
            cls.ESess.Screen.SendKeys("<Enter>")

    @classmethod
    def escribe_vision(cls, texto: str, fila: int, columna: int):
        """
        Escribe texto en una posición específica de la pantalla de VISION+.
        """
        if cls.ESess:
            cls.ESess.Screen.MoveTo(fila, columna)  # Mueve el cursor
            cls.ESess.Screen.PutString(texto, fila, columna)  # Escribe exactamente en la posición

    @classmethod
    def escribir_tecla(cls, tecla: str, esperar: bool = False):
        """
        Simula una tecla en VISION+ (por ejemplo, <Enter>, <Clear>, etc.).
        Puede esperar a que el host termine de procesar si se indica.
        """
        if cls.ESess:
            cls.ESess.Screen.SendKeys(tecla)
            if esperar:
                cls.ESess.Screen.WaitHostQuiet(1)

    @classmethod
    def leer_vision(cls, fila: int, columna: int, longitud: int) -> str:
        """
        Lee una cadena de texto desde la pantalla de VISION+.
        """
        if cls.ESess:
            return cls.ESess.Screen.GetString(fila, columna, longitud).strip()
        return ""

    @classmethod
    def ir_a_pantalla(cls, pantalla):
        """
        Navega a una pantalla específica dentro del sistema VISION.

        Parámetros:
        pantalla (str): El código de pantalla al que se desea acceder.

        Acciones:
        - Escribe el código en la posición (1, 9) de la terminal.
        - Envía la tecla <Enter> y espera la respuesta del sistema.
        """
        if cls.ESess:
            cls.escribe_vision(pantalla, 1, 9)  # Mueve el cursor a (1,9) y escribe el valor
            cls.escribir_tecla("<Enter>", esperar=True)  # Presiona <Enter> y espera a que cargue

    @classmethod
    def limpiar_pantallas(cls):
        """
        Envía varias veces la tecla <Clear> para limpiar la pantalla de VISION+ completamente.
        Esto asegura que no haya residuos de navegación o datos anteriores.
        """
        if cls.ESess:
            for _ in range(4):  # Envío 4 veces como en el código original
                cls.escribir_tecla("<Clear>", esperar=True)

    @classmethod
    def leer_texto(cls, fila, columna, longitud):
        if cls.ESess:
            return cls.ESess.Screen.Area(fila, columna, fila, columna + longitud).Value.strip()
        return ""

    @classmethod
    def escribir_texto(cls, fila, columna, texto):
        if cls.ESess:
            cls.ESess.Screen.Row = fila
            cls.ESess.Screen.Col = columna
            cls.ESess.Screen.SendKeys(texto)

    @classmethod
    def cerrar_vision_app(cls):
        if cls.vision_process:
            try:
                cls.vision_process.terminate()
                print("✅ VISION cerrado correctamente.")
            except Exception as e:
                print("❌ Error al cerrar VISION:", e)
        else:
            print("⚠️ No hay proceso de VISION registrado para cerrar.")
