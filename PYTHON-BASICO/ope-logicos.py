edad = 20
tiene_dinero = True
tiene_pase = False

# Ejemplo con 'and' (Ambas deben ser True)
print(edad >= 18 and tiene_dinero)  # Resultado: True

# Ejemplo con 'or' (Al menos una debe ser True)
print(tiene_dinero or tiene_pase)   # Resultado: True

# Ejemplo con 'not' (Invierte el resultado)
print(not tiene_pase)               # Resultado: True (porque tiene_pase es False)
