"""
Reto editable del estudiante
Semana 12 - Scripts, respaldos y reportes

Mejora implementada:
La funcion genera una alerta personalizada cuando detecta condiciones que pueden
requerir revision inmediata en la finca: lluvia muy alta, produccion de leche baja
o ausencia de cosecha de maiz.
"""


def _leer_numero(registro, campo, valor_por_defecto=0.0):
    """Lee un valor numerico del registro de forma segura."""
    try:
        return float(registro.get(campo, valor_por_defecto))
    except (TypeError, ValueError):
        return valor_por_defecto


def generar_alerta_personalizada(registro):
    """
    Recibe un registro de produccion y retorna una alerta si detecta una
    condicion especial.

    Parametro:
        registro: diccionario con datos de un dia.

    Retorna:
        Texto con alerta o None si no hay alerta.
    """
    fecha = registro.get("fecha", "fecha no registrada")
    leche_litros = _leer_numero(registro, "leche_litros")
    maiz_kg = _leer_numero(registro, "maiz_kg")
    lluvia_mm = _leer_numero(registro, "lluvia_mm")

    if lluvia_mm > 60:
        return f"{fecha}: alerta critica por lluvia muy alta ({lluvia_mm} mm)."

    if leche_litros < 20:
        return f"{fecha}: alerta por produccion de leche baja ({leche_litros} litros)."

    if maiz_kg == 0:
        return f"{fecha}: alerta porque no se registro cosecha de maiz."

    return None


# Ejemplo de prueba manual
if __name__ == "__main__":
    ejemplo = {
        "fecha": "2026-05-20",
        "leche_litros": 18,
        "maiz_kg": 30,
        "lluvia_mm": 65,
    }

    alerta = generar_alerta_personalizada(ejemplo)
    print("Alerta generada:", alerta)
