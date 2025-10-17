from models.cachorro import Cachorro
from models.gato import Gato
from models.passaro import Passaro
from models.cliente import Cliente
 
class PetShop:
    def __init__(self, nome):
        self.nome = nome
        self.animais = []
        self.clientes = []
        self.vendas = []
 
    def adicionar_animal(self, animal):
        self.animais.append(animal)
        print(f"Animal '{animal.nome}' adicionado ao pet shop.")
 
    def cadastrar_cliente(self, cliente):
        self.clientes.append(cliente)
        print(f"Cliente '{cliente.nome}' cadastrado com sucesso.")
 
    def buscar_animal(self, nome_animal):
        for a in self.animais:
            if a.nome.lower() == nome_animal.lower():
                return a
        return None
 
    def buscar_cliente(self, nome_cliente):
        for c in self.clientes:
            if c.nome.lower() == nome_cliente.lower():
                return c
        return None
 
    def vender_animal(self, nome_animal, nome_cliente):
        animal = self.buscar_animal(nome_animal)
        cliente = self.buscar_cliente(nome_cliente)
 
        if animal and cliente:
            cliente.adicionar_compra(animal)
            self.vendas.append((cliente, animal))
            self.animais.remove(animal)
            print(f"Venda realizada! {animal.nome} vendido para {cliente.nome}.")
        elif not animal:
            print(" Animal nao encontrado.")
        elif not cliente:
            print("Cliente nao encontrado.")
 
    def listar_animais_disponiveis(self):
        if not self.animais:
            print("Nenhum animal disponivel no momento.")
            return
        print("=== ANIMAIS DISPONIVEIS ===")
        for a in self.animais:
            tipo = a.__class__.__name__
            print(f"{a.nome} ({tipo}) - {a.idade} anos - R$ {a.get_preco():.2f}")
 
    def relatorio_vendas(self):
        print("=== RELATORIO DE VENDAS ===")
        if not self.vendas:
            print("Nenhuma venda realizada ainda.")
            return
        total_geral = 0
        for cliente, animal in self.vendas:
            print(f"{animal.nome} vendido para {cliente.nome} - R$ {animal.get_preco():.2f}")
            total_geral += animal.get_preco()
        print(f"Total arrecadado: R$ {total_geral:.2f}")
 
 

 