n = 10

def fibonacci_recursivo(n):
    if n <= 1:
        return n
    return fibonacci_recursivo(n-1) + fibonacci_recursivo(n-2)


def fibonacci_sn(n):
    if n == 0:
        return []
    elif n == 1:
        return [0]
    
    secuencia = [0, 1]
    for i in range(2, n):
        secuencia.append(secuencia[-1] + secuencia[-2])
    return secuencia

# Imprimir resultados
print("Fibonacci recursivo:")
for i in range(n):
    print(fibonacci_recursivo(i), end=" ")

print("\n\nFibonacci iterativo:")
print(fibonacci_sn(n))

