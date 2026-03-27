class laptop:

    def __init__(self,nombre,precio):
        self.nombre = nombre.strip().title()
        self.precio = precio

    def __str__(self):
        return f"Laptop {self.nombre} - Precio: ${self.precio} USD"
    
    @property
    def convertir_a_mxn(self):
        return self.precio * 18.5
        

laptops_raw = [
    ("  HUAWEI D16 ", 850), 
    (" hp Victus  ", 720), 
    (" LENOVO slim ", 550), 
    (" MacBook Air ", 1100)
]

laptops = list(map(lambda x : laptop(x[0],x[1]) , laptops_raw))

baratas = list(filter(lambda laps : laps.precio < 1000 , laptops ))

for x in laptops:
    print(x)

for x in baratas:
    print(f'Modelo : {x.nombre} | Precio $:{x.convertir_a_mxn :,.2f} MXN')
