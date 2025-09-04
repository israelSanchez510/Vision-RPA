import pandas as pd

class LogHandler:
    cont_log = 1  # contador inicial de fila (simula la variable cont_log)
    log_df = pd.DataFrame(columns=[chr(i) for i in range(65, 77)])  # columnas A a L (12 columnas)

    @classmethod
    def escribir_log(cls, *valores):
        """
        Escribe los valores en la fila actual del DataFrame log_df, columnas A-L.
        Luego incrementa cont_log para la siguiente fila.
        """
        if len(valores) != 12:
            raise ValueError("Se esperan exactamente 12 valores para escribir en el log")

        # Convertir fila actual en diccionario para asignar valores en columnas A-L
        fila_dict = {chr(65 + i): valores[i] for i in range(12)}
        # Agregar fila al DataFrame
        cls.log_df = pd.concat([cls.log_df, pd.DataFrame([fila_dict])], ignore_index=True)
        cls.cont_log += 1

    @classmethod
    def guardar_log(cls, archivo="log.xlsx"):
        """
        Guarda el DataFrame log_df en un archivo Excel.
        """
        cls.log_df.to_excel(archivo, index=False)

    @staticmethod
    def limpiar_log():
        """
        Limpia el contenido del log actual. Esta función puede borrar un archivo,
        limpiar una lista en memoria o limpiar un archivo de Excel, según la implementación.
        """
        # Ejemplo: si estás escribiendo en Excel:
        import openpyxl

        ruta_excel = "ruta/del/archivo.xlsx"
        wb = openpyxl.load_workbook(ruta_excel)
        hoja = wb["LOG"]

        for fila in hoja.iter_rows(min_row=2):
            for celda in fila:
                celda.value = None

        wb.save(ruta_excel)