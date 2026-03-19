# Datos crudos (Simulación de entrada de datos)
laptops_raw = [
    ("  HUAWEI D16 ", 850), 
    (" hp Victus  ", 720), 
    (" LENOVO slim ", 550), 
    (" MacBook Air ", 1100)
]

# Transformación: Nombre limpio como llave y precio en MXN como valor
# Solo para equipos menores a 1000 USD
final_catalog = {
    lap[0].strip().lower(): lap[1] * 18.5 
    for lap in laptops_raw 
    if lap[1] < 1000
}

# Mostrar resultados
print("--- Catálogo de Laptops Disponibles (Precios en MXN) ---")
for modelo, precio in final_catalog.items():
    print(f"Laptop: {modelo:<15} | Precio: ${precio:,.2f}")