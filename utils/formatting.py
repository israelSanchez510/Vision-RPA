def formato_monto(x: float) -> str:
    """
    Convierte un número decimal en una cadena con formato fijo sin punto decimal,
    rellenando con ceros a la izquierda hasta 9 enteros y 2 decimales.

    Ejemplo:
    1234.56 -> "00000123456"

    Parámetros:
    x (float): Monto a formatear.

    Retorna:
    str: Monto formateado sin punto decimal.
    """
    # Formatear el número con 9 enteros y 2 decimales, rellenando con ceros a la izquierda
    formatted = f"{x:011.2f}"  # Ejemplo: 000001234.56
    # Remover el punto decimal
    resultado = formatted.replace('.', '')
    return resultado