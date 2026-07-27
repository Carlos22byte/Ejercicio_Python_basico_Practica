# Tema: if - elif - else

# Guarda una temperatura.

# Mayor a 35 → Muy caluroso
# Entre 20 y 35 → Clima agradable
# Menor a 20 → Hace frío

temperatura = 9
if temperatura > 35:
    print("muy caluroso")
elif temperatura >= 20 and temperatura < 35:
    print("clima agradable")
else:
    print("esta bueno el frio")