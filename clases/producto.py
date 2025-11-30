class Producto:
    def __init__(self, nombre, categoria, precio, caantidad):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.cantidad = caantidad
    
    def actualizar_cantidad(self, cantidad):
        self.cantidad = cantidad
    
    def mostrar_informacion(self):
        return f"Producto: {self.nombre}, Categoria: {self.categoria}, Precio: {self.precio}, Cantidad: {self.cantidad}"
    