from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    producto1 = Producto("Seco de chivo", 5.50, "Plato fuerte")
    producto2 = Producto("Jugo de naranja", 2.00, "Bebida")
    cliente1 = Cliente("Christian Ramos", "0990000000", 4)

    restaurante = Restaurante("Ramitos Restaurant")
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_cliente(cliente1)
    print(f"=== PRODUCTOS REGISTRADOS - {restaurante.nombre_restaurante} ===")
    restaurante.mostrar_productos()
    print(f"=== CLIENTES REGISTRADOS - {restaurante.nombre_restaurante} ===")
    restaurante.mostrar_clientes()
if __name__ == "__main__":
    main()    
