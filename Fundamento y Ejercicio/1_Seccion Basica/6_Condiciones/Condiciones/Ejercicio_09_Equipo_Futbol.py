# Usa tu lista de jugadores.

# Si tiene exactamente 11 jugadores:
# Equipo completo

# Caso contrario:
# Equipo incompleto

jugadores = ["valencia", "di maria", "messi", "ronaldo", "yambal", "pedri", "iniesta","garcia", 
            "olmo", "hincapie", "pacho"]



if len(jugadores) == 11:
    print("hay completo")
else:
    print("incompleto")



# Ahora sí tiene sentido:
# Más de 11 → incompleto (según la regla del ejercicio)
# Menos de 11 → incompleto
# Exactamente 11 → completo


# if len(jugadores) > 11 or len(jugadores) < 11:
#     print("equipo incompleto")
# else:
#     print("equipo completo")
