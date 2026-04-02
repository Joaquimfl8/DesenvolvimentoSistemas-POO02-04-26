class Animal:
    def __init__(self, nome: str):
        self.nome = nome
    
    def emitir_som(self):
        print("Barulho de animal")
        
        
class Gato(Animal):
    def emitir_som(self):
        print(f"{self.nome}: Miau!")
        

cat = Gato("Jefferson")
cat.emitir_som()