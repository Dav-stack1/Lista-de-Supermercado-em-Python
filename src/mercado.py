produtos = {
    1: {"nome": "Arroz", "preco": 25.90},
    2: {"nome": "Feijão", "preco": 8.50},
    3: {"nome": "Macarrão", "preco": 6.99},
    4: {"nome": "Leite", "preco": 5.75},
    5: {"nome": "Café", "preco": 18.40}
}

carrinho = []

def mostrar_menu():
    print("\n=== MERCADO ===")
    print("1 - Ver produtos")
    print("2 - Adicionar produto ao carrinho")
    print("3 - Ver carrinho")
    print("4 - Ver total")
    print("5 - Sair")


while True:

    mostrar_menu()

    opcao = input("Escolha uma opção: ")

    # Ver produtos
    if opcao == "1":

        print("\n=== PRODUTOS DISPONÍVEIS ===")

        for codigo, produto in produtos.items():
            print(f"{codigo} - {produto['nome']} | R$ {produto['preco']:.2f}")

    # Adicionar produto
    elif opcao == "2":

        codigo = int(input("Digite o código do produto: "))

        if codigo in produtos:

            carrinho.append(produtos[codigo])

            print(f"{produtos[codigo]['nome']} adicionado ao carrinho.")

        else:
            print("Produto inválido.")

    # Ver carrinho
    elif opcao == "3":

        print("\n=== CARRINHO ===")

        if len(carrinho) == 0:
            print("Carrinho vazio.")

        else:
            for produto in carrinho:
                print(f"- {produto['nome']} | R$ {produto['preco']:.2f}")

    # Ver total
    elif opcao == "4":

        total = 0

        for produto in carrinho:
            total += produto["preco"]

        print(f"\nTotal da compra: R$ {total:.2f}")

    # Sair
    elif opcao == "5":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida.")