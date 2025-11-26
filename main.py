from gestor import GestorEstoque

gestor = GestorEstoque()

while True:
    print("\n==== SISTEMA DE ESTOQUE ====")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Atualizar quantidade")
    print("4 - Remover produto")
    print("5 - Registrar venda")
    print("0 - Sair")

    opc = input("Escolha: ")

    if opc == "1":
        nome = input("Nome: ")
        descricao = input("Descrição: ")
        quantidade = int(input("Quantidade: "))
        preco = float(input("Preço: "))
        gestor.cadastrar_produto(nome, descricao, quantidade, preco)

    elif opc == "2":
        gestor.listar_produtos()

    elif opc == "3":
        idp = int(input("ID do produto: "))
        qtd = int(input("Nova quantidade: "))
        gestor.atualizar_quantidade(idp, qtd)

    elif opc == "4":
        idp = int(input("ID: "))
        gestor.remover_produto(idp)

    elif opc == "5":
        idp = int(input("ID do produto: "))
        qtd = int(input("Quantidade vendida: "))
        gestor.registrar_venda(idp, qtd)

    elif opc == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
