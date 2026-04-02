class Produto:
    def __init__(self, nome: str, preco: float, quantidade_estoque: int):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade_estoque
        
    def calcular_valor_total(self) -> str:
        result = (self.preco * self.quantidade)
        return result
    

teclado = Produto("Teclado", 100, 5)
print(f"Valor do estoque: R${teclado.calcular_valor_total():.2f}")