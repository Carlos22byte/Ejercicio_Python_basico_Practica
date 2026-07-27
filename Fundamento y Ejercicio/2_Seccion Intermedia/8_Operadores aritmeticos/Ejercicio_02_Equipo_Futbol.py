# Ejercicio 3: Equipo de Fútbol
# Crea una lista con 11 jugadores.

# Muestra:
# Lista completa
# Primer jugador
# Quinto jugador
# Último jugador

# Compara:
# ¿La lista tiene 11 elementos?
# ¿La lista tiene más de 8 elementos?

jugadores = ["messi", "ronaldo", "Yambal", "Mbappe", "pedri", "jong", "cancelo", "bale", "marcelo", 
            "iniesta", "fermin"]

# mostrar
print(jugadores)
print(jugadores[0])
print(jugadores[5])
print(jugadores[10])

# comparar
resultado = len(jugadores) == 11
print(resultado)

resultado1 = len(jugadores) > 8
print(resultado1)