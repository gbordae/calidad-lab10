def total(monto):
    if monto < 0:
        raise ValueError("Monto negativo")
    if monto > 100:          # DEFECTO INTENCIONAL: debe ser >= 100
        return monto - 10
    return monto