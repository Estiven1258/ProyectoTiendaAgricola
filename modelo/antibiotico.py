"""
Clase Antibiotico.
Representa un antibiótico para animales de granja.
"""

from enum import Enum
from .producto import Producto


class TipoAnimal(Enum):
    """Enumeración de tipos de animales"""
    BOVINOS = "Bovinos"
    CAPRINOS = "Caprinos"
    PORCINOS = "Porcinos"


class Antibiotico(Producto):
    """
    Clase que representa un antibiótico para animales de granja.
    Hereda de Producto.
    """
    
    DOSIS_MINIMA = 400
    DOSIS_MAXIMA = 600
    
    def __init__(self, nombre: str, precio: float, dosis: float, 
                 tipo_animal: TipoAnimal):
        """
        Constructor de la clase Antibiotico.
        
        Args:
            nombre (str): Nombre del antibiótico
            precio (float): Precio del antibiótico
            dosis (float): Dosis en Kg (debe estar entre 400 y 600)
            tipo_animal (TipoAnimal): Tipo de animal al que se aplica
            
        Raises:
            ValueError: Si algún parámetro es inválido
        """
        super().__init__(nombre, precio)
        
        if not isinstance(tipo_animal, TipoAnimal):
            raise ValueError(f"El tipo de animal debe ser uno de: "
                           f"{', '.join([t.value for t in TipoAnimal])}")
        
        if dosis < self.DOSIS_MINIMA or dosis > self.DOSIS_MAXIMA:
            raise ValueError(f"La dosis debe estar entre {self.DOSIS_MINIMA}Kg "
                           f"y {self.DOSIS_MAXIMA}Kg")
            
        self._dosis = dosis
        self._tipo_animal = tipo_animal
    
    @property
    def dosis(self) -> float:
        """Retorna la dosis del antibiótico en Kg"""
        return self._dosis
    
    @dosis.setter
    def dosis(self, valor: float):
        """Establece la dosis del antibiótico"""
        if valor < self.DOSIS_MINIMA or valor > self.DOSIS_MAXIMA:
            raise ValueError(f"La dosis debe estar entre {self.DOSIS_MINIMA}Kg "
                           f"y {self.DOSIS_MAXIMA}Kg")
        self._dosis = valor
    
    @property
    def tipo_animal(self) -> TipoAnimal:
        """Retorna el tipo de animal al que se aplica"""
        return self._tipo_animal
    
    @tipo_animal.setter
    def tipo_animal(self, tipo: TipoAnimal):
        """Establece el tipo de animal"""
        if not isinstance(tipo, TipoAnimal):
            raise ValueError(f"El tipo de animal debe ser uno de: "
                           f"{', '.join([t.value for t in TipoAnimal])}")
        self._tipo_animal = tipo
    
    def es_aplicable_a(self, tipo: TipoAnimal) -> bool:
        """
        Verifica si el antibiótico es aplicable a un tipo de animal.
        
        Args:
            tipo (TipoAnimal): Tipo de animal a verificar
            
        Returns:
            bool: True si es aplicable, False en caso contrario
        """
        return self._tipo_animal == tipo
    
    def __str__(self) -> str:
        """Representación en string del antibiótico"""
        return (f"{super().__str__()} | Dosis: {self._dosis}Kg | "
                f"Para: {self._tipo_animal.value}")
    
    def __repr__(self) -> str:
        """Representación técnica del antibiótico"""
        return (f"Antibiotico(nombre='{self.nombre}', precio={self.precio}, "
                f"dosis={self._dosis}, tipo_animal={self._tipo_animal})")