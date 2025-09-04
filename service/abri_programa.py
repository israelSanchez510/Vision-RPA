import subprocess
import os

# Ruta del archivo .edp
archivo = r"C:\Users\IsraelS\Documents\Vision_Productivo.edp"

# Abrir el archivo con el programa predeterminado en Windows
subprocess.Popen([archivo], shell=True)