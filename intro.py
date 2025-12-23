class Bicicleta:
    def __init__(self, cor, modelo, ano, valor):
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
        self.valor = valor
        
    def buzinar(self):
        print("Plim Plim...")
        
    def __str__(self):
        return f"{self.__class__.__name__}: {[f'{chave}={valor}' for chave, valor in self.__dict__.items()]}"
    
b1 = Bicicleta("Azul", "Monark", 2020, 200)
b1.buzinar()
print(b1.modelo, b1.cor)
    
b2 = Bicicleta("verde", "monark", 2000, 189)
print(b2)

