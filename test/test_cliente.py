"""
Pruebas unitarias para la clase Cliente.
"""

import pytest
from modelo.cliente import Cliente
from modelo.factura import Factura


class TestCliente:
    """Clase de pruebas para Cliente"""
    
    def test_crear_cliente_valido(self):
        """Prueba la creación de un cliente válido"""
        cliente = Cliente(
            nombre="Juan Pérez",
            cedula="1234567890"
        )
        
        assert cliente.nombre == "Juan Pérez"
        assert cliente.cedula == "1234567890"
        assert cliente.obtener_cantidad_facturas() == 0
    
    def test_cliente_nombre_vacio(self):
        """Prueba que no se pueda crear con nombre vacío"""
        with pytest.raises(ValueError, match="nombre del cliente es obligatorio"):
            Cliente(nombre="", cedula="1234567890")
    
    def test_cliente_nombre_solo_espacios(self):
        """Prueba que no se pueda crear con nombre de solo espacios"""
        with pytest.raises(ValueError, match="nombre del cliente es obligatorio"):
            Cliente(nombre="   ", cedula="1234567890")
    
    def test_cliente_cedula_vacia(self):
        """Prueba que no se pueda crear con cédula vacía"""
        with pytest.raises(ValueError, match="cédula del cliente es obligatoria"):
            Cliente(nombre="Juan Pérez", cedula="")
    
    def test_cliente_cedula_solo_espacios(self):
        """Prueba que no se pueda crear con cédula de solo espacios"""
        with pytest.raises(ValueError, match="cédula del cliente es obligatoria"):
            Cliente(nombre="Juan Pérez", cedula="   ")
    
    def test_agregar_factura(self):
        """Prueba agregar una factura al cliente"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        # La factura se agrega automáticamente en el constructor de Factura
        assert cliente.obtener_cantidad_facturas() == 1
        assert factura in cliente.facturas
    
    def test_agregar_multiples_facturas(self):
        """Prueba agregar múltiples facturas al cliente"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura1 = Factura(fecha="2023-04-18", cliente=cliente)
        factura2 = Factura(fecha="2023-05-20", cliente=cliente)
        factura3 = Factura(fecha="2023-06-15", cliente=cliente)
        
        assert cliente.obtener_cantidad_facturas() == 3
    
    def test_agregar_factura_none(self):
        """Prueba que no se pueda agregar una factura None"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        
        with pytest.raises(ValueError, match="factura no puede ser None"):
            cliente.agregar_factura(None)
    
    def test_obtener_total_compras_sin_facturas(self):
        """Prueba obtener total de compras sin facturas"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        
        assert cliente.obtener_total_compras() == 0
    
    def test_obtener_total_compras_con_facturas(self):
        """Prueba obtener total de compras con facturas"""
        from modelo.fertilizante import Fertilizante
        
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura1 = Factura(fecha="2023-04-18", cliente=cliente)
        factura2 = Factura(fecha="2023-05-20", cliente=cliente)
        
        producto1 = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        producto2 = Fertilizante(
            nombre="Urea",
            precio=30000,
            registro_ica="ICA456",
            frecuencia_aplicacion=20,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        factura1.agregar_producto(producto1)
        factura2.agregar_producto(producto2)
        
        # Total: 50000 + 30000 = 80000
        assert cliente.obtener_total_compras() == 80000
    
    def test_obtener_facturas_retorna_copia(self):
        """Prueba que obtener_facturas retorne una copia de la lista"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        facturas = cliente.facturas
        facturas.clear()  # Intentar modificar la copia
        
        # La lista original no debe verse afectada
        assert cliente.obtener_cantidad_facturas() == 1
    
    def test_str_representation(self):
        """Prueba la representación en string"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        
        resultado = str(cliente)
        assert "Juan Pérez" in resultado
        assert "1234567890" in resultado
        assert "Facturas: 0" in resultado
    
    def test_str_representation_con_facturas(self):
        """Prueba la representación en string con facturas"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        Factura(fecha="2023-04-18", cliente=cliente)
        Factura(fecha="2023-05-20", cliente=cliente)
        
        resultado = str(cliente)
        assert "Facturas: 2" in resultado
    
    def test_cliente_con_nombre_largo(self):
        """Prueba crear cliente con nombre largo"""
        nombre_largo = "Juan Pablo Esteban Pérez González Rodríguez"
        cliente = Cliente(nombre=nombre_largo, cedula="1234567890")
        
        assert cliente.nombre == nombre_largo
    
    def test_cliente_con_cedula_alfanumerica(self):
        """Prueba crear cliente con cédula alfanumérica"""
        cliente = Cliente(nombre="Juan Pérez", cedula="ABC123XYZ")
        
        assert cliente.cedula == "ABC123XYZ"