#!/usr/bin/env python3
"""
Cuadratura Gaussiana

Implementa el método de cuadratura gaussiana para calcular de forma númerica integrales definidas.
"""

import numpy as np

def gaussxw(N):
    """
    Calcula puntos y pesos de cuadratura Gauss-Legendre.
    
    Args:
        N (int): Número de puntos de cuadratura
        
    Returns:
        tuple: (puntos, pesos) en el intervalo [-1, 1]
        
    Example:
        >>> x, w = gaussxw(3)
        >>> Puntos: [-0.77459667  0.          0.77459667]
    """
    x, w = np.polynomial.legendre.leggauss(N)
    return x, w

def gaussxwab(a, b, x, w):
    """
    Transforma puntos y pesos al intervalo [a, b].
    
    Args:
        a (float): Límite inferior
        b (float): Límite superior  
        x (array): Puntos en [-1, 1]
        w (array): Pesos en [-1, 1]
        
    Returns:
        tuple: (puntos_transformados, pesos_escalados)
        
    Example:
        >>> x = [-1, 0, 1]
        >>> x_new, w_new = gaussxwab(0, 2, x, [1,1,1])
        >>> Puntos transformados: [0, 1, 2]. Pesos transformados: [1, 1, 1]
    """
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w

def integrando(x):
    """
    Corresponde con la función que se desea integrar: f(x) = x⁶ - x²·sin(2x)
    
    Args:
        x (float): Punto donde se evalúa la función
        
    Returns:
        float: Valor de la función en el punto dado
        
    Example:
        >>> resultado = integrando(1.0)
        >>> print(resultado)
        >>> f(1) = 0.0907025732
    """
    return x**6 - x**2 * np.sin(2*x)

def calcular_integral():
    """
    Calcula la integral usando cuadratura gaussiana. Empieza con N = 0, y va aumentando su valor progresivamente hasta que el error de la integral sea menor a 10e-20. Esta integral se calculó analíticamente usando integración por partes.
    
    Returns:
        float: Valor aproximado de la integral
        
    Example:
        >>> ./gaussian_cuadrature.py
        >>> 316.12324168772444
    """
    
    N = 0
    valor_real = 2186/7 + 0.25*(2*np.sin(2) - 6*np.sin(6) - np.cos(2) + 17*np.cos(6))
    error = 100
    
    while error > 1e-20:
        N += 1
        x, w = gaussxw(N)
        x, w = gaussxwab(1, 3, x, w)
        I = np.sum(integrando(x) * w)
        error = np.abs(valor_real - I)
    
    print(f"Integral calculada con {N} puntos: {I}")
    return I

if __name__ == "__main__":
    calcular_integral()
