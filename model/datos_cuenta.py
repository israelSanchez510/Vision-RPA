from dataclasses import dataclass

@dataclass
class DatosCuenta:
    nota: str = ""
    desc: str = ""
    desc2: str = ""
    desc3: str = ""

    num_edos_cta: float = 0.0
    cta_erronea: bool = False
    seguro_valida: bool = False

    cobranza: float = 0.0
    interes: float = 0.0
    interesord: float = 0.0
    iva: float = 0.0

    seguro1: float = 0.0
    seguro2: float = 0.0
    seguro3: float = 0.0
    seguro4: float = 0.0
    seguro5: float = 0.0
    seguro6: float = 0.0
    seguro7: float = 0.0

    int_seguro1: float = 0.0
    int_seguro2: float = 0.0
    int_seguro3: float = 0.0
    int_seguro4: float = 0.0
    int_seguro5: float = 0.0
    int_seguro6: float = 0.0
    int_seguro7: float = 0.0

    def limpiar(self):
        """
        Reinicia todos los valores del objeto DatosCuenta a sus valores predeterminados.
        """
        self.cobranza = 0.0
        self.desc = ""
        self.desc2 = ""
        self.desc3 = ""

        self.int_seguro1 = 0.0
        self.int_seguro2 = 0.0
        self.int_seguro3 = 0.0
        self.int_seguro4 = 0.0
        self.int_seguro5 = 0.0
        self.int_seguro6 = 0.0
        self.int_seguro7 = 0.0

        self.interes = 0.0
        self.interesord = 0.0
        self.nota = ""
        self.num_edos_cta = 0.0

        self.seguro1 = 0.0
        self.seguro2 = 0.0
        self.seguro3 = 0.0
        self.seguro4 = 0.0
        self.seguro5 = 0.0
        self.seguro6 = 0.0
        self.seguro7 = 0.0
