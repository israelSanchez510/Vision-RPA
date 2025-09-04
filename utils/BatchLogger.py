from openpyxl import load_workbook

class BatchLogger:
    def __init__(self, filepath, sheet_name="BATCH"):
        """
        Inicializa el logger de batch.
        Carga el archivo Excel y selecciona la hoja BATCH.
        """
        self.filepath = filepath
        self.wb = load_workbook(filepath)
        self.sheet = self.wb[sheet_name]
        # Inicia en la siguiente fila disponible después del último dato
        self.row = self.sheet.max_row + 1

    def escribir_batch(self, *valores):
        """
        Escribe una fila en la hoja BATCH con hasta 11 valores.
        Cada valor se escribe en columnas de la A a la K.
        Luego incrementa la fila para la próxima escritura.
        """
        for col_index, valor in enumerate(valores, start=1):
            self.sheet.cell(row=self.row, column=col_index).value = valor
        self.row += 1  # Mover a la siguiente fila
        self.wb.save(self.filepath)  # Guardar cambios en el archivo