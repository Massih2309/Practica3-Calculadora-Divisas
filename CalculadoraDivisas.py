
def exchange_money(budget, exchange_rate):
    """
    Calcula la conversión de una moneda original a una extranjera.
    Fórmula: presupuesto / tasa_de_cambio
    """
    # Validación para evitar división por cero
    if exchange_rate <= 0:
        return "Error: La tasa de cambio debe ser mayor a cero."
    
    conversion = budget / exchange_rate
    return conversion

# --- SECCIÓN DE PRUEBAS CON DATOS REALES ---

# 1. Ejemplo de la práctica (Japón)
# Tasa: 1 Yen = 0.0075 USD
presupuesto_usd = 300
tasa_japon = 0.0075
resultado_japon = exchange_money(presupuesto_usd, tasa_japon)
print(f"En Japón, con ${presupuesto_usd} USD recibes: {resultado_japon} Yenes")

# 2. Prueba con México (Tasa real aprox: 1 MXN = 0.056 USD)
tasa_mexico = 0.056
resultado_mexico = exchange_money(presupuesto_usd, tasa_mexico)
print(f"En México, con ${presupuesto_usd} USD recibes: {resultado_mexico:.2f} Pesos")

# 3. Prueba con Reino Unido (Tasa real aprox: 1 GBP = 1.28 USD)
tasa_uk = 1.28
resultado_uk = exchange_money(presupuesto_usd, tasa_uk)
print(f"En Reino Unido, con ${presupuesto_usd} USD recibes: {resultado_uk:.2f} Libras")