"""
Clase base abstracta Producto.
Define la estructura común para todos los productos de la tienda.
"""

from abc import ABC, abstractmethod


class Producto(ABC):
    """
    Clase abstracta que representa un producto genérico.
    Todos los productos deben heredar de esta clase.
    """
    
    def __init__(self, nombre: str, precio: float):
        """
        Constructor de la clase Producto.
        
        Args:
            nombre (str): Nombre del producto
            precio (float): Precio del producto
            
        Raises:
            ValueError: Si algún parámetro es inválido
        """
        if not nombre or nombre.strip() == "":
            raise ValueError("El nombre del producto es obligatorio")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a 0")
            
        self._nombre = nombre
        self._precio = precio
    
    @property
    def nombre(self) -> str:
        """Retorna el nombre del producto"""
        return self._nombre
    
    @property
    def precio(self) -> float:
        """Retorna el precio del producto"""
        return self._precio
    
    @precio.setter
    def precio(self, valor: float):
        """Establece el precio del producto"""
        if valor <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        self._precio = valor
    
    def __str__(self) -> str:
        """Representación en string del producto"""
        return f"{self._nombre} - ${self._precio:,.2f}"
    
    def __repr__(self) -> str:
        """Representación técnica del producto"""
        return f"{self.__class__.__name__}(nombre='{self._nombre}', precio={self._precio})"