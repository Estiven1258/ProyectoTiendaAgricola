"""
Clase ControlPlagas.
Representa un producto para control de plagas.
"""

from .producto_control import ProductoControl


class ControlPlagas(ProductoControl):
    """
    Clase que representa un producto de control de plagas.
    Hereda de ProductoControl.
    """
    
    def __init__(self, nombre: str, precio: float, registro_ica: str, 
                 frecuencia_aplicacion: int, periodo_carencia: int):
        """
        Constructor de la clase ControlPlagas.
        
        Args:
            nombre (str): Nombre del producto de control de plagas
            precio (float): Precio del producto
            registro_ica (str): Registro ICA del producto
            frecuencia_aplicacion (int): Frecuencia de aplicación en días
            periodo_carencia (int): Periodo de carencia en días (tiempo entre 
                                   última aplicación y cosecha)
            
        Raises:
            ValueError: Si algún parámetro es inválido
        """
        super().__init__(nombre, precio, registro_ica, frecuencia_aplicacion)
        
        if periodo_carencia < 0:
            raise ValueError("El periodo de carencia no puede ser negativo")
            
        self._periodo_carencia = periodo_carencia
    
    @property
    def periodo_carencia(self) -> int:
        """Retorna el periodo de carencia en días"""
        return self._periodo_carencia
    
    @periodo_carencia.setter
    def periodo_carencia(self, dias: int):
        """Establece el periodo de carencia"""
        if dias < 0:
            raise ValueError("El periodo de carencia no puede ser negativo")
        self._periodo_carencia = dias
    
    def es_seguro_cosechar(self, dias_desde_aplicacion: int) -> bool:
        """
        Verifica si es seguro cosechar después de aplicar el producto.
        
        Args:
            dias_desde_aplicacion (int): Días transcurridos desde la última aplicación
            
        Returns:
            bool: True si ya pasó el periodo de carencia, False en caso contrario
        """
        return dias_desde_aplicacion >= self._periodo_carencia
    
    def __str__(self) -> str:
        """Representación en string del control de plagas"""
        return (f"{super().__str__()} | "
                f"Periodo de carencia: {self._periodo_carencia} días")
    
    def __repr__(self) -> str:
        """Representación técnica del control de plagas"""
        return (f"ControlPlagas(nombre='{self.nombre}', precio={self.precio}, "
                f"registro_ica='{self.registro_ica}', "
                f"frecuencia_aplicacion={self.frecuencia_aplicacion}, "
                f"periodo_carencia={self._periodo_carencia})")