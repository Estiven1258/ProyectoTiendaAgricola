"""
Sistema de Facturación para Tienda Agrícola
Programa principal que demuestra el uso de todas las clases del sistema.
"""

from modelo.cliente import Cliente
from modelo.factura import Factura
from modelo.fertilizante import Fertilizante
from modelo.control_plagas import ControlPlagas
from modelo.antibiotico import Antibiotico, TipoAnimal


def imprimir_separador():
    """Imprime una línea separadora"""
    print("\n" + "=" * 80 + "\n")


def main():
    """Función principal del programa"""
    print("=" * 80)
    print(" " * 20 + "SISTEMA DE FACTURACIÓN - TIENDA AGRÍCOLA")
    print("=" * 80)
    
    # ========== CREAR CLIENTES ==========
    imprimir_separador()
    print(" CREANDO CLIENTES...")
    
    cliente1 = Cliente(
        nombre="Juan Pérez García",
        cedula="1234567890"
    )
    print(f" Cliente creado: {cliente1}")
    
    cliente2 = Cliente(
        nombre="María López Rodríguez",
        cedula="9876543210"
    )
    print(f" Cliente creado: {cliente2}")
    
    # ========== CREAR PRODUCTOS ==========
    imprimir_separador()
    print(" CREANDO PRODUCTOS...")
    
    # Fertilizantes
    fertilizante1 = Fertilizante(
        nombre="Abono NPK 20-20-20",
        precio=50000,
        registro_ica="ICA-FERT-001",
        frecuencia_aplicacion=15,
        fecha_ultima_aplicacion="2025-10-15"
    )
    print(f" Fertilizante: {fertilizante1}")
    
    fertilizante2 = Fertilizante(
        nombre="Urea Granulada",
        precio=35000,
        registro_ica="ICA-FERT-002",
        frecuencia_aplicacion=30,
        fecha_ultima_aplicacion="2025-10-20"
    )
    print(f" Fertilizante: {fertilizante2}")
    
    # Control de Plagas
    control_plagas1 = ControlPlagas(
        nombre="Insecticida Cipermetrina",
        precio=75000,
        registro_ica="ICA-PLAG-001",
        frecuencia_aplicacion=20,
        periodo_carencia=30
    )
    print(f" Control de Plagas: {control_plagas1}")
    
    control_plagas2 = ControlPlagas(
        nombre="Fungicida Mancozeb",
        precio=65000,
        registro_ica="ICA-PLAG-002",
        frecuencia_aplicacion=14,
        periodo_carencia=21
    )
    print(f" Control de Plagas: {control_plagas2}")
    
    # Antibióticos
    antibiotico1 = Antibiotico(
        nombre="Penicilina Bovina 500ml",
        precio=120000,
        dosis=450,
        tipo_animal=TipoAnimal.BOVINOS
    )
    print(f" Antibiótico: {antibiotico1}")
    
    antibiotico2 = Antibiotico(
        nombre="Oxitetraciclina Porcina",
        precio=95000,
        dosis=500,
        tipo_animal=TipoAnimal.PORCINOS
    )
    print(f" Antibiótico: {antibiotico2}")
    
    antibiotico3 = Antibiotico(
        nombre="Enrofloxacina Caprina",
        precio=85000,
        dosis=420,
        tipo_animal=TipoAnimal.CAPRINOS
    )
    print(f" Antibiótico: {antibiotico3}")
    
    # ========== CREAR FACTURAS Y AGREGAR PRODUCTOS ==========
    imprimir_separador()
    print(" CREANDO FACTURAS...")
    
    # Factura 1 - Cliente 1
    print(f"\n--- Factura para {cliente1.nombre} ---")
    factura1 = Factura(fecha="2025-11-03", cliente=cliente1)
    factura1.agregar_producto(fertilizante1)
    factura1.agregar_producto(control_plagas1)
    factura1.agregar_producto(antibiotico1)
    
    print(f" {factura1}")
    print(f"  Productos en la factura:")
    for i, producto in enumerate(factura1.productos, 1):
        print(f"    {i}. {producto.nombre} - ${producto.precio:,.2f}")
    
    # Factura 2 - Cliente 1
    print(f"\n--- Segunda factura para {cliente1.nombre} ---")
    factura2 = Factura(fecha="2025-11-10", cliente=cliente1)
    factura2.agregar_producto(fertilizante2)
    factura2.agregar_producto(antibiotico2)
    
    print(f" {factura2}")
    print(f"  Productos en la factura:")
    for i, producto in enumerate(factura2.productos, 1):
        print(f"    {i}. {producto.nombre} - ${producto.precio:,.2f}")
    
    # Factura 3 - Cliente 2
    print(f"\n--- Factura para {cliente2.nombre} ---")
    factura3 = Factura(fecha="2025-11-05", cliente=cliente2)
    factura3.agregar_producto(control_plagas2)
    factura3.agregar_producto(antibiotico3)
    factura3.agregar_producto(fertilizante1)
    
    print(f" {factura3}")
    print(f"  Productos en la factura:")
    for i, producto in enumerate(factura3.productos, 1):
        print(f"    {i}. {producto.nombre} - ${producto.precio:,.2f}")
    
    # ========== RESUMEN DE CLIENTES ==========
    imprimir_separador()
    print(" RESUMEN DE CLIENTES Y SUS COMPRAS")
    
    print(f"\n{cliente1}")
    print(f"Total de compras: ${cliente1.obtener_total_compras():,.2f}")
    print(f"Facturas registradas:")
    for i, factura in enumerate(cliente1.facturas, 1):
        print(f"  {i}. Fecha: {factura.fecha} | Total: ${factura.valor_total:,.2f} | Productos: {factura.obtener_cantidad_productos()}")
    
    print(f"\n{cliente2}")
    print(f"Total de compras: ${cliente2.obtener_total_compras():,.2f}")
    print(f"Facturas registradas:")
    for i, factura in enumerate(cliente2.facturas, 1):
        print(f"  {i}. Fecha: {factura.fecha} | Total: ${factura.valor_total:,.2f} | Productos: {factura.obtener_cantidad_productos()}")
    
    # ========== DEMOSTRACIÓN DE MÉTODOS ESPECIALES ==========
    imprimir_separador()
    print(" DEMOSTRACIONES ADICIONALES")
    
    # Verificar seguridad de cosecha
    print(f"\n• Control de Plagas: {control_plagas1.nombre}")
    print(f"  Periodo de carencia: {control_plagas1.periodo_carencia} días")
    print(f"  ¿Seguro cosechar después de 25 días? {control_plagas1.es_seguro_cosechar(25)}")
    print(f"  ¿Seguro cosechar después de 30 días? {control_plagas1.es_seguro_cosechar(30)}")
    print(f"  ¿Seguro cosechar después de 35 días? {control_plagas1.es_seguro_cosechar(35)}")
    
    # Verificar aplicabilidad de antibióticos
    print(f"\n• Antibiótico: {antibiotico1.nombre}")
    print(f"  Tipo de animal: {antibiotico1.tipo_animal.value}")
    print(f"  ¿Aplicable a Bovinos? {antibiotico1.es_aplicable_a(TipoAnimal.BOVINOS)}")
    print(f"  ¿Aplicable a Porcinos? {antibiotico1.es_aplicable_a(TipoAnimal.PORCINOS)}")
    
    # ========== ESTADÍSTICAS FINALES ==========
    imprimir_separador()
    print(" ESTADÍSTICAS FINALES")
    
    total_clientes = 2
    total_facturas = cliente1.obtener_cantidad_facturas() + cliente2.obtener_cantidad_facturas()
    total_ventas = cliente1.obtener_total_compras() + cliente2.obtener_total_compras()
    
    print(f"\n• Total de clientes registrados: {total_clientes}")
    print(f"• Total de facturas generadas: {total_facturas}")
    print(f"• Total de ventas: ${total_ventas:,.2f}")
    print(f"• Promedio por factura: ${total_ventas/total_facturas:,.2f}")
    
    imprimir_separador()
    print(" SISTEMA DE FACTURACIÓN EJECUTADO EXITOSAMENTE")
    print("=" * 80)


if __name__ == "__main__":
    main()