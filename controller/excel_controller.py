from service.excel_service import ExcelService

class ExcelController:
    @staticmethod
    def procesar_carpeta(carpeta: str):
        macro = "Inicio_Click"  # Cambia por el nombre real del macro
        servicio = ExcelService(carpeta, macro)
        servicio.ejecutar_macro_en_archivos(argumento=3)
