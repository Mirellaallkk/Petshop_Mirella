class Cliente:
    def __init__(self, nome, telefone):
        self.nome = nome
        self.telefone = telefone
        self.__compras = []  # Lista privada de animais comprados
 
    def adicionar_compra(self, animal):
        self.__compras.append(animal)
 
    def get_total_gasto(self):
        total = sum(a.get_preco() for a in self.__compras)
        return total
 
    def listar_compras(self):
        if not self.__compras:
            return "Nenhuma compra realizada."
        texto = f"=== COMPRAS DE {self.nome} ===\n"
        for a in self.__compras:
            texto += f"- {a.info()}\n"
        texto += f"Total gasto: R$ {self.get_total_gasto():.2f}"
        return texto
 
 
 