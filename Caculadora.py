class Calculadora:
    def somar(self, a: float, b: float):
        return a + b
    
    def subtrair(self, a: float, b: float):
        return a - b
    
    def multiplicar(self, a: float, b: float):
        return a * b
    
    def dividir(self, a: float, b: float):
        return a / b
    
a = 10
b = 5

print(f"{a} + {b} = {Calculadora.somar(a, b)}")