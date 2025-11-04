"""
Clase Factura.
Representa una factura o pedido de la tienda agrícola.
"""

from datetime import datetime
from typing import List
from .producto import Producto
from .cliente import Cliente


class Factura:
    """
    Clase que representa una factura o pedido.
    Una factura pertenece a un cliente y contiene múltiples productos.
    """
    
    def __init__(self, fecha: str, cliente: Cliente):
        """
        Constructor de la clase Factura.
        
        Args:
            fecha (str): Fecha de la factura (formato: YYYY-MM-DD)
            cliente (Cliente): Cliente al que pertenece la factura
            
        Raises:
            ValueError: Si algún parámetro es inválido
        """
        if not fecha or fecha.strip() == "":
            raise ValueError("La fecha de la factura es obligatoria")
        
        # Validar formato de fecha
        try:
            datetime.strptime(fecha, "%Y-%m-%d")
        except ValueError:
            raise ValueError("La fecha debe tener el formato YYYY-MM-DD")
        
        if cliente is None:
            raise ValueError("El cliente no puede ser None")
            
        self._fecha = fecha
        self._cliente = cliente
        self._productos = []  # Relación de composición 1:N con Producto
        self._valor_total = 0.0
        
        # Agregar esta factura al historial del cliente
        cliente.agregar_factura(self)
    
    @property
    def fecha(self) -> str:
        """Retorna la fecha de la factura"""
        return self._fecha
    
    @property
    def cliente(self) -> Cliente:
        """Retorna el cliente de la factura"""
        return self._cliente
    
    @property
    def productos(self) -> List[Producto]:
        """Retorna la lista de productos de la factura"""
        return self._productos.copy()  # Retorna una copia para proteger la lista interna
    
    @property
    def valor_total(self) -> float:
        """Retorna el valor total de la factura"""
        return self._valor_total
    
    def agregar_producto(self, producto: Producto) -> None:
        """
        Agrega un producto a la factura y recalcula el total.
        
        Args:
            producto (Producto): Producto a agregar
            
        Raises:
            ValueError: Si el producto es None o inválido
        """
        if producto is None:
            raise ValueError("El producto no puede ser None")
        if not isinstance(producto, Producto):
            raise ValueError("El objeto debe ser una instancia de Producto")
            
        self._productos.append(producto)
        self._calcular_total()
    
    def remover_producto(self, producto: Producto) -> bool:
        """
        Remueve un producto de la factura y recalcula el total.
        
        Args:
            producto (Producto): Producto a remover
            
        Returns:
            bool: True si se removió exitosamente, False si no se encontró
        """
        if producto in self._productos:
            self._productos.remove(producto)
            self._calcular_total()
            return True
        return False
    
    def _calcular_total(self) -> None:
        """Calcula el valor total de la factura sumando el precio de todos los productos"""
        self._valor_total = sum(producto.precio for producto in self._productos)
    
    def obtener_cantidad_productos(self) -> int:
        """
        Retorna la cantidad de productos en la factura.
        
        Returns:
            int: Número de productos
        """
        return len(self._productos)
    
    def __str__(self) -> str:
        """Representación en string de la factura"""
        return (f"Factura [{self._fecha}] | Cliente: {self._cliente.nombre} | "
                f"Productos: {len(self._productos)} | Total: ${self._valor_total:,.2f}")
    
    def __repr__(self) -> str:
        """Representación técnica de la factura"""
        return (f"Factura(fecha='{self._fecha}', cliente={self._cliente.nombre}, "
                f"productos={len(self._productos)}, valor_total={self._valor_total})")