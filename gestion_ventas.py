class gestion_ventas:
    def __init__(self):
        self.IVA = 0.19
        self.COSTO_ENVIO = 1000
        self.nombre =""
        self.precio_base = 0
        self.distancia_kilometro = 0
        self.valor_iva = 0
        self.total_recargos = 0
        self.precio_final = 0
        self.valor_envio = 0


    def ingresar_datos(self):     

        while True:
            try:
                self.nombre = input("Ingrese el nobre del producto: ")
                self.precio_base = int(input("Ingrese el precio base del producto: ").replace(".", ""))
                self.distancia_kilometro = float(input("Ingres la distancia en kilometros: ").replace(",", "."))
                if self.nombre and self.precio_base and self.distancia_kilometro:
                    break
            except:
                print("Datos incorrectos")

    def precio_productos(self):        
        self.valor_iva = self.precio_base * self.IVA

        if self.distancia_kilometro > 1:
            self.valor_envio = self.distancia_kilometro * self.COSTO_ENVIO
            self.total_recargos = self.valor_iva  + self.valor_envio
         
        else:
            self.valor_envio = 0
            self.total_recargos = self.valor_iva
           

        self.precio_final = self.precio_base + self.valor_iva + self.valor_envio


    
    def __str__(self):
        texto_envio = "Envío Gratis" if self.valor_envio == 0 else f"${self.valor_envio:.2f}".replace(".",",")
        return(
                f"Nombre Producto: {self.nombre}\n"
                f"Precio base: {self.precio_base}\n".replace(".",",") +
                f"Monto IVA: {self.valor_iva:.2f}\n".replace(".",",") + 
                f"Costo de envío: {texto_envio}\n" + 
                f"Precio final: {self.precio_final:.2f}\n".replace(".",",") + 
                f"Total impuesto y recargo: {self.total_recargos:.2f}".replace(".",",")

        )

    
if __name__ =="__main__":
    ventas = gestion_ventas()
    ventas.ingresar_datos()
    ventas.precio_productos()
    print(ventas)