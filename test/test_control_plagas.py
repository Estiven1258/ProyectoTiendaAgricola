"""
Pruebas unitarias para la clase ControlPlagas.
"""

import pytest
from modelo.control_plagas import ControlPlagas


class TestControlPlagas:
    """Clase de pruebas para ControlPlagas"""
    
    def test_crear_control_plagas_valido(self):
        """Prueba la creación de un control de plagas válido"""
        control = ControlPlagas(
            nombre="Insecticida XYZ",
            precio=75000,
            registro_ica="ICA789012",
            frecuencia_aplicacion=20,
            periodo_carencia=30
        )
        
        assert control.nombre == "Insecticida XYZ"
        assert control.precio == 75000
        assert control.registro_ica == "ICA789012"
        assert control.frecuencia_aplicacion == 20
        assert control.periodo_carencia == 30
    
    def test_control_plagas_periodo_carencia_cero(self):
        """Prueba que se pueda crear con periodo de carencia cero"""
        control = ControlPlagas(
            nombre="Insecticida XYZ",
            precio=75000,
            registro_ica="ICA789012",
            frecuencia_aplicacion=20,
            periodo_carencia=0
        )
        
        assert control.periodo_carencia == 0
    
    def test_control_plagas_periodo_carencia_negativo(self):
        """Prueba que no se pueda crear con periodo de carencia negativo"""
        with pytest.raises(ValueError, match="periodo de carencia no puede ser negativo"):
            ControlPlagas(
                nombre="Insecticida XYZ",
                precio=75000,
                registro_ica="ICA789012",
                frecuencia_aplicacion=20,
                periodo_carencia=-5
            )
    
    def test_modificar_periodo_carencia(self):
        """Prueba modificar el periodo de carencia"""
        control = ControlPlagas(
            nombre="Insecticida XYZ",
            precio=75000,
            registro_ica="ICA789012",
            frecuencia_aplicacion=20,
            periodo_carencia=30
        )
        
        control.periodo_carencia = 45
        assert control.periodo_carencia == 45
    
    def test_modificar_periodo_carencia_negativo(self):
        """Prueba que no se pueda modificar con periodo negativo"""
        control = ControlPlagas(
            nombre="Insecticida XYZ",
            precio=75000,
            registro_ica="ICA789012",
            frecuencia_aplicacion=20,
            periodo_carencia=30
        )
        
        with pytest.raises(ValueError, match="periodo de carencia no puede ser negativo"):
            control.periodo_carencia = -10
    
    def test_es_seguro_cosechar_antes_periodo(self):
        """Prueba que no sea seguro cosechar antes del periodo de carencia"""
        control = ControlPlagas(
            nombre="Insecticida XYZ",
            precio=75000,
            registro_ica="ICA789012",
            frecuencia_aplicacion=20,
            periodo_carencia=30
        )
        
        assert control.es_seguro_cosechar(20) == False
    
    def test_es_seguro_cosechar_en_periodo_exacto(self):
        """Prueba que sea seguro cosechar exactamente en el periodo de carencia"""
        control = ControlPlagas(
            nombre="Insecticida XYZ",
            precio=75000,
            registro_ica="ICA789012",
            frecuencia_aplicacion=20,
            periodo_carencia=30
        )
        
        assert control.es_seguro_cosechar(30) == True
    
    def test_es_seguro_cosechar_despues_periodo(self):
        """Prueba que sea seguro cosechar después del periodo de carencia"""
        control = ControlPlagas(
            nombre="Insecticida XYZ",
            precio=75000,
            registro_ica="ICA789012",
            frecuencia_aplicacion=20,
            periodo_carencia=30
        )
        
        assert control.es_seguro_cosechar(45) == True
    
    def test_herencia_producto_control(self):
        """Prueba que ControlPlagas herede correctamente de ProductoControl"""
        control = ControlPlagas(
            nombre="Insecticida XYZ",
            precio=75000,
            registro_ica="ICA789012",
            frecuencia_aplicacion=20,
            periodo_carencia=30
        )
        
        # Debe tener los atributos heredados
        assert hasattr(control, 'nombre')
        assert hasattr(control, 'precio')
        assert hasattr(control, 'registro_ica')
        assert hasattr(control, 'frecuencia_aplicacion')
    
    def test_str_representation(self):
        """Prueba la representación en string"""
        control = ControlPlagas(
            nombre="Insecticida XYZ",
            precio=75000,
            registro_ica="ICA789012",
            frecuencia_aplicacion=20,
            periodo_carencia=30
        )
        
        resultado = str(control)
        assert "Insecticida XYZ" in resultado
        assert "30" in resultado
        assert "Periodo de carencia" in resultado
    
    def test_periodo_carencia_largo(self):
        """Prueba con periodo de carencia largo"""
        control = ControlPlagas(
            nombre="Insecticida Fuerte",
            precio=100000,
            registro_ica="ICA789012",
            frecuencia_aplicacion=30,
            periodo_carencia=180
        )
        
        assert control.periodo_carencia == 180
        assert control.es_seguro_cosechar(200) == True