# Ejemplo de uso

En el programa se debe cambiar los valores del integrando, los límites de integración y el valor real esperado. Estos corresponden, respectivamente, a las funciones "integrando", "gaussxwab" y el valor float "valor_real". Al modificar estos valores, se puede calcular cualquier integral deseada. 
Supongamos que se desea calcular la integral de e^x desde x = 0 hasta 1. En ese caso habría que cambiar, en la función integrando, el return que viene por return np.exp(x).
Luego, habría que cambiar valor_real = np.exp(1) - 1.
Finalmente, hay que cambiar la línea que reescala los valores de x y w por: x, w = gaussxwab(0, 1, x, w)

Notar que este método requiere conocer el valor real de la integral Si se quisiera hacer sin conocerlo, sería suficiente con fijar el valor de N, y eliminando el while que busca reducir el error.
