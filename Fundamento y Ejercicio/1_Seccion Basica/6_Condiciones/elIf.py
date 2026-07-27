ingeso_mensual = 10000
gastos_mensual = 8000
if ingeso_mensual > 1000:
    if ingeso_mensual - gastos_mensual < 0:
        print("los veo dificil")
    elif ingeso_mensual - gastos_mensual > 4000:
        print("esta bien")
    else:
        print("esto no te alcanza")
elif ingeso_mensual > 10000:
    print("est bien en lationamerica")
else: 
    print("pobre")