class Cliente:
    def __init__(self, nombre, telefono, mesa):
        self.nombre = nombre
        self.telefono = telefono
        self.mesa = mesa 

    def mostrar_informacion(self):
        return f"Cliente: {self.nombre} | Telefono: {self.telefono} | Mesa: {self.mesa}"

    def __str__(self):
        return f"{self.nombre} - Mesa {self.mesa}"
    