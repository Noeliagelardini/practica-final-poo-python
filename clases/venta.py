from datetime import datetime
from itertools import product



class Venta:
    def __init__(self, cliente, lista_de_productos):
        self.cliente = cliente
        self.lista_de_productos = lista_de_productos
        self.fecha = datetime.now()  #la fecha se crea ne la fecha que se instancie
        self.total = self.calcular_total() #el total se va a calcular con un metodo de la misma clase

    def calcular_total(self):
        return sum(producto.precio for producto in self.lista_de_productos)
    
    def registrar_venta(self):
        self.cliente.registrar_compra(self)
        return f"Venta registrada: {self.mostrar_informacion()}"
    
    def mostrar_informacion(self):
        productos = ", ".join([product.nombre for producto in self.lista_de_productos])  #", " es para unir los productos con esas estructura; que va a devolver  el producto y el nombre
        return f"Cliente: {self.cliente.nombre}, Productos: {productos}, Total: {self.total}"
