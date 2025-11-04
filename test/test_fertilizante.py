"""
Pruebas unitarias para la clase Fertilizante.
"""

import pytest
from modelo.fertilizante import Fertilizante


class TestFertilizante:
    """Clase de pruebas para Fertilizante"""
    
    def test_crear_fertilizante_valido(self):
        """Prueba la creación de un fertilizante válido"""
        fertilizante = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123456",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        assert fertilizante.nombre == "Abono NPK"
        assert fertilizante.precio == 50000
        assert fertilizante.registro_ica == "ICA123456"
        assert fertilizante.frecuencia_aplicacion == 15
        assert fertilizante.fecha_ultima_aplicacion == "2023-04-01"
    
    def test_fertilizante_fecha_vacia(self):
        """Prueba que no se pueda crear con fecha vacía"""
        with pytest.raises(ValueError, match="fecha de última aplicación es obligatoria"):
            Fertilizante(
                nombre="Abono NPK",
                precio=50000,
                registro_ica="ICA123456",
                frecuencia_aplicacion=15,
                fecha_ultima_aplicacion=""
            )
    
    def test_fertilizante_fecha_formato_invalido(self):
        """Prueba que no se pueda crear con formato de fecha inválido"""
        with pytest.raises(ValueError, match="fecha debe tener el formato YYYY-MM-DD"):
            Fertilizante(
                nombre="Abono NPK",
                precio=50000,
                registro_ica="ICA123456",
                frecuencia_aplicacion=15,
                fecha_ultima_aplicacion="01/04/2023"
            )
    
    def test_fertilizante_fecha_invalida(self):
        """Prueba que no se pueda crear con fecha inválida"""
        with pytest.raises(ValueError, match="fecha debe tener el formato YYYY-MM-DD"):
            Fertilizante(
                nombre="Abono NPK",
                precio=50000,
                registro_ica="ICA123456",
                frecuencia_aplicacion=15,
                fecha_ultima_aplicacion="2023-13-45"
            )
    
    def test_modificar_fecha_ultima_aplicacion(self):
        """Prueba modificar la fecha de última aplicación"""
        fertilizante = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123456",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        fertilizante.fecha_ultima_aplicacion = "2023-05-01"
        assert fertilizante.fecha_ultima_aplicacion == "2023-05-01"
    
    def test_modificar_fecha_formato_invalido(self):
        """Prueba que no se pueda modificar con formato inválido"""
        fertilizante = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123456",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        with pytest.raises(ValueError, match="fecha debe tener el formato YYYY-MM-DD"):
            fertilizante.fecha_ultima_aplicacion = "01-04-2023"
    
    def test_herencia_producto_control(self):
        """Prueba que Fertilizante herede correctamente de ProductoControl"""
        fertilizante = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123456",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        # Debe tener los atributos heredados
        assert hasattr(fertilizante, 'nombre')
        assert hasattr(fertilizante, 'precio')
        assert hasattr(fertilizante, 'registro_ica')
        assert hasattr(fertilizante, 'frecuencia_aplicacion')
    
    def test_str_representation(self):
        """Prueba la representación en string"""
        fertilizante = Fertilizante(
            nombre="Abono NPK",
            precio=50000,
            registro_ica="ICA123456",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        resultado = str(fertilizante)
        assert "Abono NPK" in resultado
        assert "2023-04-01" in resultado
    
    def test_valores_extremos_precio(self):
        """Prueba con valores extremos de precio"""
        fertilizante = Fertilizante(
            nombre="Fertilizante Caro",
            precio=999999.99,
            registro_ica="ICA123456",
            frecuencia_aplicacion=15,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        assert fertilizante.precio == 999999.99
    
    def test_frecuencia_aplicacion_larga(self):
        """Prueba con frecuencia de aplicación larga"""
        fertilizante = Fertilizante(
            nombre="Fertilizante Lento",
            precio=50000,
            registro_ica="ICA123456",
            frecuencia_aplicacion=365,
            fecha_ultima_aplicacion="2023-04-01"
        )
        
        assert fertilizante.frecuencia_aplicacion == 365