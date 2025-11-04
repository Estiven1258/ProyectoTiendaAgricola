"""
Clase Cliente.
Representa un cliente de la tienda agrícola.
"""

from typing import List, TYPE_CHECKING

# Importación condicional para evitar dependencia circular
if TYPE_CHECKING:
    from .factura import Factura


class Cliente:
    """
    Clase que representa un cliente de la tienda.
    Un cliente puede tener múltiples facturas asociadas.
    """
    
    def __init__(self, nombre: str, cedula: str):
        """
        Constructor de la clase Cliente.
        
        Args:
            nombre (str): Nombre del cliente
            cedula (str): Cédula del cliente
            
        Raises:
            ValueError: Si algún parámetro es inválido
        """
        if not nombre or nombre.strip() == "":
            raise ValueError("El nombre del cliente es obligatorio")
        if not cedula or cedula.strip() == "":
            raise ValueError("La cédula del cliente es obligatoria")
            
        self._nombre = nombre
        self._cedula = cedula
        self._facturas = []  # Relación de composición 1:N con Factura
    
    @property
    def nombre(self) -> str:
        """Retorna el nombre del cliente"""
        return self._nombre
    
    @property
    def cedula(self) -> str:
        """Retorna la cédula del cliente"""
        return self._cedula
    
    @property
    def facturas(self) -> List['Factura']:
        """Retorna la lista de facturas del cliente"""
        return self._facturas.copy()  # Retorna una copia para proteger la lista interna
    
    def agregar_factura(self, factura: 'Factura') -> None:
        """
        Agrega una factura al historial del cliente.
        
        Args:
            factura (Factura): Factura a agregar
            
        Raises:
            ValueError: Si la factura es None
        """
        if factura is None:
            raise ValueError("La factura no puede ser None")
            
        self._facturas.append(factura)
    
    def obtener_total_compras(self) -> float:
        """
        Calcula el total de todas las compras del cliente.
        
        Returns:
            float: Suma del valor total de todas las facturas
        """
        return sum(factura.valor_total for factura in self._facturas)
    
    def obtener_cantidad_facturas(self) -> int:
        """
        Retorna la cantidad de facturas del cliente.
        
        Returns:
            int: Número de facturas
        """
        return len(self._facturas)
    
    def __str__(self) -> str:
        """Representación en string del cliente"""
        return (f"Cliente: {self._nombre} | Cédula: {self._cedula} | "
                f"Facturas: {len(self._facturas)}")
    
    def __repr__(self) -> str:
        """Representación técnica del cliente"""
        return f"Cliente(nombre='{self._nombre}', cedula='{self._cedula}')"