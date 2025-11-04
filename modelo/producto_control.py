"""
Clase ProductoControl.
Representa productos de control (Fertilizantes y Control de Plagas).
"""

from .producto import Producto


class ProductoControl(Producto):
    """
    Clase que representa productos de control agrícola.
    Incluye fertilizantes y controles de plagas.
    """
    
    def __init__(self, nombre: str, precio: float, registro_ica: str, 
                 frecuencia_aplicacion: int):
        """
        Constructor de la clase ProductoControl.
        
        Args:
            nombre (str): Nombre del producto
            precio (float): Precio del producto
            registro_ica (str): Registro ICA del producto
            frecuencia_aplicacion (int): Frecuencia de aplicación en días
            
        Raises:
            ValueError: Si algún parámetro es inválido
        """
        super().__init__(nombre, precio)
        
        if not registro_ica or registro_ica.strip() == "":
            raise ValueError("El registro ICA es obligatorio")
        if frecuencia_aplicacion <= 0:
            raise ValueError("La frecuencia de aplicación debe ser mayor a 0 días")
            
        self._registro_ica = registro_ica
        self._frecuencia_aplicacion = frecuencia_aplicacion
    
    @property
    def registro_ica(self) -> str:
        """Retorna el registro ICA del producto"""
        return self._registro_ica
    
    @property
    def frecuencia_aplicacion(self) -> int:
        """Retorna la frecuencia de aplicación en días"""
        return self._frecuencia_aplicacion
    
    @frecuencia_aplicacion.setter
    def frecuencia_aplicacion(self, dias: int):
        """Establece la frecuencia de aplicación"""
        if dias <= 0:
            raise ValueError("La frecuencia de aplicación debe ser mayor a 0 días")
        self._frecuencia_aplicacion = dias
    
    def __str__(self) -> str:
        """Representación en string del producto de control"""
        return (f"{super().__str__()} | ICA: {self._registro_ica} | "
                f"Aplicar cada {self._frecuencia_aplicacion} días")
    
    def __repr__(self) -> str:
        """Representación técnica del producto de control"""
        return (f"{self.__class__.__name__}(nombre='{self.nombre}', "
                f"precio={self.precio}, registro_ica='{self._registro_ica}', "
                f"frecuencia_aplicacion={self._frecuencia_aplicacion})")