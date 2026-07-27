# Crea variables para:
# Nombre
# Cargo
# Horas trabajadas
# Pago por hora

# Calcula:
# Salario total

# Muestra:
# Todos los datos
# El salario total

# Realiza comparaciones:
# ¿Las horas trabajadas son mayores que 40?
# ¿El salario es mayor o igual a 1000?

nombre = "carlos"
cargo = "Ingeniero sistema"
hora = 3
pago_por_hora = 300

salario_total = hora * pago_por_hora
print(salario_total)

# mostrar por pantalla
print(f"empleado: {nombre}, Su cargo: {cargo}, Su hora: {hora}, su pago por hora: {pago_por_hora}")

# realizar comparaciones
trabajos = hora > 40
print(trabajos)

salario = salario_total >= 1000
print(salario)
