"""
Pruebas unitarias para la clase ProductoControl.
"""

import pytest
from modelo.producto_control import ProductoControl


class TestProductoControl:
    """Clase de pruebas para ProductoControl"""
    
    def test_crear_producto_control_valido(self):
        """Prueba la creación de un producto de control válido"""
        producto = ProductoControl(
            nombre="Producto Control Test",
            precio=50000,
            registro_ica="ICA123456",
            frecuencia_aplicacion=15
        )
        
        assert producto.nombre == "Producto Control Test"
        assert producto.precio == 50000
        assert producto.registro_ica == "ICA123456"
        assert producto.frecuencia_aplicacion == 15
    
    def test_producto_control_nombre_vacio(self):
        """Prueba que no se pueda crear con nombre vacío"""
        with pytest.raises(ValueError, match="nombre del producto es obligatorio"):
            ProductoControl(
                nombre="",
                precio=50000,
                registro_ica="ICA123456",
                frecuencia_aplicacion=15
            )
    
    def test_producto_control_precio_negativo(self):
        """Prueba que no se pueda crear con precio negativo"""
        with pytest.raises(ValueError, match="precio debe ser mayor a 0"):
            ProductoControl(
                nombre="Producto Test",
                precio=-1000,
                registro_ica="ICA123456",
                frecuencia_aplicacion=15
            )
    
    def test_producto_control_precio_cero(self):
        """Prueba que no se pueda crear con precio cero"""
        with pytest.raises(ValueError, match="precio debe ser mayor a 0"):
            ProductoControl(
                nombre="Producto Test",
                precio=0,
                registro_ica="ICA123456",
                frecuencia_aplicacion=15
            )
    
    def test_producto_control_registro_ica_vacio(self):
        """Prueba que no se pueda crear con registro ICA vacío"""
        with pytest.raises(ValueError, match="registro ICA es obligatorio"):
            ProductoControl(
                nombre="Producto Test",
                precio=50000,
                registro_ica="",
                frecuencia_aplicacion=15
            )
    
    def test_producto_control_frecuencia_negativa(self):
        """Prueba que no se pueda crear con frecuencia negativa"""
        with pytest.raises(ValueError, match="frecuencia de aplicación debe ser mayor a 0"):
            ProductoControl(
                nombre="Producto Test",
                precio=50000,
                registro_ica="ICA123456",
                frecuencia_aplicacion=-5
            )
    
    def test_producto_control_frecuencia_cero(self):
        """Prueba que no se pueda crear con frecuencia cero"""
        with pytest.raises(ValueError, match="frecuencia de aplicación debe ser mayor a 0"):
            ProductoControl(
                nombre="Producto Test",
                precio=50000,
                registro_ica="ICA123456",
                frecuencia_aplicacion=0
            )
    
    def test_modificar_precio(self):
        """Prueba modificar el precio de un producto"""
        producto = ProductoControl(
            nombre="Producto Test",
            precio=50000,
            registro_ica="ICA123456",
            frecuencia_aplicacion=15
        )
        
        producto.precio = 60000
        assert producto.precio == 60000
    
    def test_modificar_frecuencia_aplicacion(self):
        """Prueba modificar la frecuencia de aplicación"""
        producto = ProductoControl(
            nombre="Producto Test",
            precio=50000,
            registro_ica="ICA123456",
            frecuencia_aplicacion=15
        )
        
        producto.frecuencia_aplicacion = 30
        assert producto.frecuencia_aplicacion == 30
    
    def test_str_representation(self):
        """Prueba la representación en string"""
        producto = ProductoControl(
            nombre="Producto Test",
            precio=50000,
            registro_ica="ICA123456",
            frecuencia_aplicacion=15
        )
        
        resultado = str(producto)
        assert "Producto Test" in resultado
        assert "50,000.00" in resultado
        assert "ICA123456" in resultado
        assert "15" in resultado