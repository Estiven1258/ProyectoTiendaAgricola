"""
Pruebas unitarias para la clase Factura.
"""

import pytest
from modelo.cliente import Cliente
from modelo.factura import Factura
from modelo.fertilizante import Fertilizante
from modelo.control_plagas import ControlPlagas
from modelo.antibiotico import Antibiotico, TipoAnimal


class TestFactura:
    """Clase de pruebas para Factura"""
    
    def test_crear_factura_valida(self):
        """Prueba la creación de una factura válida"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        assert factura.fecha == "2023-04-18"
        assert factura.cliente == cliente
        assert factura.valor_total == 0
        assert factura.obtener_cantidad_productos() == 0
    
    def test_factura_fecha_vacia(self):
        """Prueba que no se pueda crear con fecha vacía"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        
        with pytest.raises(ValueError, match="fecha de la factura es obligatoria"):
            Factura(fecha="", cliente=cliente)
    
    def test_factura_fecha_formato_invalido(self):
        """Prueba que no se pueda crear con formato de fecha inválido"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        
        with pytest.raises(ValueError, match="fecha debe tener el formato YYYY-MM-DD"):
            Factura(fecha="18/04/2023", cliente=cliente)
    
    def test_factura_fecha_invalida(self):
        """Prueba que no se pueda crear con fecha inválida"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        
        with pytest.raises(ValueError, match="fecha debe tener el formato YYYY-MM-DD"):
            Factura(fecha="2023-13-45", cliente=cliente)
    
    def test_factura_cliente_none(self):
        """Prueba que no se pueda crear con cliente None"""
        with pytest.raises(ValueError, match="cliente no puede ser None"):
            Factura(fecha="2023-04-18", cliente=None)
    
    def test_agregar_producto_fertilizante(self):
        """Prueba agregar un fertilizante a la factura"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        fertilizante = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        factura.agregar_producto(fertilizante)
        
        assert factura.obtener_cantidad_productos() == 1
        assert factura.valor_total == 50000
        assert fertilizante in factura.productos
    
    def test_agregar_producto_control_plagas(self):
        """Prueba agregar un control de plagas a la factura"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        control = ControlPlagas(
            nombre="Insecticida XYZ",
            precio=75000,
            registro_ica="ICA789",
            frecuencia_aplicacion=20,
            periodo_carencia=30
        )
        
        factura.agregar_producto(control)
        
        assert factura.obtener_cantidad_productos() == 1
        assert factura.valor_total == 75000
    
    def test_agregar_producto_antibiotico(self):
        """Prueba agregar un antibiótico a la factura"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        antibiotico = Antibiotico(
            nombre="Penicilina Bovina",
            precio=120000,
            dosis=450,
            tipo_animal=TipoAnimal.BOVINOS
        )
        
        factura.agregar_producto(antibiotico)
        
        assert factura.obtener_cantidad_productos() == 1
        assert factura.valor_total == 120000
    
    def test_agregar_multiples_productos(self):
        """Prueba agregar múltiples productos a la factura"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        fertilizante = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        control = ControlPlagas(
            nombre="Insecticida XYZ",
            precio=75000,
            registro_ica="ICA789",
            frecuencia_aplicacion=20,
            periodo_carencia=30
        )
        
        antibiotico = Antibiotico(
            nombre="Penicilina Bovina",
            precio=120000,
            dosis=450,
            tipo_animal=TipoAnimal.BOVINOS
        )
        
        factura.agregar_producto(fertilizante)
        factura.agregar_producto(control)
        factura.agregar_producto(antibiotico)
        
        assert factura.obtener_cantidad_productos() == 3
        assert factura.valor_total == 245000  # 50000 + 75000 + 120000
    
    def test_agregar_producto_none(self):
        """Prueba que no se pueda agregar un producto None"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        with pytest.raises(ValueError, match="producto no puede ser None"):
            factura.agregar_producto(None)
    
    def test_remover_producto_existente(self):
        """Prueba remover un producto existente de la factura"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        fertilizante = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        factura.agregar_producto(fertilizante)
        resultado = factura.remover_producto(fertilizante)
        
        assert resultado == True
        assert factura.obtener_cantidad_productos() == 0
        assert factura.valor_total == 0
    
    def test_remover_producto_no_existente(self):
        """Prueba remover un producto que no existe en la factura"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        fertilizante = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        resultado = factura.remover_producto(fertilizante)
        
        assert resultado == False
        assert factura.obtener_cantidad_productos() == 0
    
    def test_remover_producto_recalcula_total(self):
        """Prueba que remover un producto recalcule el total correctamente"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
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
        
        factura.agregar_producto(producto1)
        factura.agregar_producto(producto2)
        
        assert factura.valor_total == 80000
        
        factura.remover_producto(producto1)
        
        assert factura.valor_total == 30000
        assert factura.obtener_cantidad_productos() == 1
    
    def test_obtener_productos_retorna_copia(self):
        """Prueba que obtener_productos retorne una copia de la lista"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        fertilizante = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        factura.agregar_producto(fertilizante)
        
        productos = factura.productos
        productos.clear()  # Intentar modificar la copia
        
        # La lista original no debe verse afectada
        assert factura.obtener_cantidad_productos() == 1
    
    def test_factura_se_agrega_a_cliente(self):
        """Prueba que la factura se agregue automáticamente al cliente"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        assert factura in cliente.facturas
        assert cliente.obtener_cantidad_facturas() == 1
    
    def test_str_representation(self):
        """Prueba la representación en string"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        resultado = str(factura)
        assert "2023-04-18" in resultado
        assert "Juan Pérez" in resultado
        assert "Productos: 0" in resultado
    
    def test_str_representation_con_productos(self):
        """Prueba la representación en string con productos"""
        cliente = Cliente(nombre="Juan Pérez", cedula="1234567890")
        factura = Factura(fecha="2023-04-18", cliente=cliente)
        
        fertilizante = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        factura.agregar_producto(fertilizante)
        
        resultado = str(factura)
        assert "Productos: 1" in resultado
        assert "50,000.00" in resultado