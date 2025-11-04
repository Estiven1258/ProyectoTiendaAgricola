"""
Clase Fertilizante.
Representa un fertilizante agrícola.
"""

from datetime import datetime, timedelta
from .producto_control import ProductoControl


class Fertilizante(ProductoControl):
    """
    Clase que representa un fertilizante.
    Hereda de ProductoControl.
    """
    
    def __init__(self, nombre: str, precio: float, registro_ica: str, 
                 frecuencia_aplicacion: int, fecha_ultima_aplicacion: str):
        """
        Constructor de la clase Fertilizante.
        
        Args:
            nombre (str): Nombre del fertilizante
            precio (float): Precio del fertilizante
            registro_ica (str): Registro ICA del fertilizante
            frecuencia_aplicacion (int): Frecuencia de aplicación en días
            fecha_ultima_aplicacion (str): Fecha de última aplicación (formato: YYYY-MM-DD)
            
        Raises:
            ValueError: Si algún parámetro es inválido
        """
        super().__init__(nombre, precio, registro_ica, frecuencia_aplicacion)
        
        if not fecha_ultima_aplicacion or fecha_ultima_aplicacion.strip() == "":
            raise ValueError("La fecha de última aplicación es obligatoria")
        
        # Validar formato de fecha
        try:
            datetime.strptime(fecha_ultima_aplicacion, "%Y-%m-%d")
        except ValueError:
            raise ValueError("La fecha debe tener el formato YYYY-MM-DD")
            
        self._fecha_ultima_aplicacion = fecha_ultima_aplicacion
    
    @property
    def fecha_ultima_aplicacion(self) -> str:
        """Retorna la fecha de última aplicación"""
        return self._fecha_ultima_aplicacion
    
    @fecha_ultima_aplicacion.setter
    def fecha_ultima_aplicacion(self, fecha: str):
        """Establece la fecha de última aplicación"""
        if not fecha or fecha.strip() == "":
            raise ValueError("La fecha de última aplicación es obligatoria")
        
        try:
            datetime.strptime(fecha, "%Y-%m-%d")
        except ValueError:
            raise ValueError("La fecha debe tener el formato YYYY-MM-DD")
            
        self._fecha_ultima_aplicacion = fecha
    
    def dias_hasta_proxima_aplicacion(self) -> int:
        """
        Calcula los días que faltan para la próxima aplicación.
        
        Returns:
            int: Días hasta la próxima aplicación (puede ser negativo si ya pasó)
        """
        fecha_ultima = datetime.strptime(self._fecha_ultima_aplicacion, "%Y-%m-%d")
        fecha_proxima = fecha_ultima + timedelta(days=self.frecuencia_aplicacion)
        dias_restantes = (fecha_proxima - datetime.now()).days
        return dias_restantes
    
    def __str__(self) -> str:
        """Representación en string del fertilizante"""
        return (f"{super().__str__()} | "
                f"Última aplicación: {self._fecha_ultima_aplicacion}")
    
    def __repr__(self) -> str:
        """Representación técnica del fertilizante"""
        return (f"Fertilizante(nombre='{self.nombre}', precio={self.precio}, "
                f"registro_ica='{self.registro_ica}', "
                f"frecuencia_aplicacion={self.frecuencia_aplicacion}, "
                f"fecha_ultima_aplicacion='{self._fecha_ultima_aplicacion}')")