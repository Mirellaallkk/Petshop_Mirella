from models.cachorro import Cachorro
from models.gato import Gato
from models.passaro import Passaro
from models.cliente import Cliente
from models.petshop import PetShop
 
def menu():
    pet_shop = PetShop("Bichinhos & Cia")
 
    while True:
        print("\n=== PET SHOP SYSTEM ===")
        print("1. Cadastrar Animal")
        print("2. Cadastrar Cliente")
        print("3. Vender Animal")
        print("4. Listar Animais Disponiveis")
        print("5. Relatorio de Vendas")
        print("6. Sair")
 
        opcao = input("Escolha: ")
 
        if opcao == "1":
            print("\n=== CADASTRAR ANIMAL ===")
            nome = input("Nome do animal: ")
            idade = int(input("Idade: "))
            preco = float(input("Preço: R$ "))
            tipo = input("Tipo (cachorro/gato/passaro): ").lower()
 
            if tipo == "cachorro":
                animal = Cachorro(nome, idade, preco)
            elif tipo == "gato":
                animal = Gato(nome, idade, preco)
            elif tipo == "passaro":
                animal = Passaro(nome, idade, preco)
            else:
                print("Tipo invalido!")
                continue
 
            pet_shop.adicionar_animal(animal)
 
        elif opcao == "2":
            print("\n=== CADASTRAR CLIENTE ===")
            nome = input("Nome do cliente: ")
            telefone = input("Telefone: ")
            cliente = Cliente(nome, telefone)
            pet_shop.cadastrar_cliente(cliente)
 
        elif opcao == "3":
            print("\n=== VENDER ANIMAL ===")
            nome_animal = input("Nome do animal: ")
            nome_cliente = input("Nome do cliente: ")
            pet_shop.vender_animal(nome_animal, nome_cliente)
 
        elif opcao == "4":
            pet_shop.listar_animais_disponiveis()
 
        elif opcao == "5":
            pet_shop.relatorio_vendas()
 
        elif opcao == "6":
            print("Saindo... Obrigado por usar o sistema Pet Shop ")
            break
        else:
            print("Opcao invalida. Tente novamente.")
 
 
if __name__ == "__main__":
    menu()
 
 