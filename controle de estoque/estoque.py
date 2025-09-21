# Definição da classe Produto, que representa cada item do estoque
class Produto: 
    # Método construtor: inicializa os atributos de cada produto
    def __init__(self, codigo, nome, preco, quantidade):
        self.codigo = codigo        # Código do produto (ex: "001")
        self.nome = nome            # Nome do produto (ex: "Arroz")
        self.preco = preco          # Preço do produto (ex: 12.50)
        self.quantidade = quantidade # Quantidade em estoque (ex: 35)

    # Método para exibir os dados do produto formatados
    def mostrar_produto(self):
        print(f"Código: {self.codigo}, Nome: {self.nome}, Preço: R${self.preco:.2f}, Quantidade: {self.quantidade}")


# Lista onde vamos guardar todos os produtos cadastrados
estoque = []


# Função para cadastrar um novo produto
def cadastrar_produto():
    codigo = input("Digite o código do produto: ")                 # Pede o código
    nome = input("Digite o nome do produto: ")                     # Pede o nome
    preco = float(input("Digite o preço do produto: ").replace(",", "."))  # Pede o preço (aceita vírgula e converte para float)
    quantidade = int(input("Digite a quantidade em estoque: "))    # Pede a quantidade

    # Cria um objeto Produto com os dados digitados
    produto = Produto(codigo, nome, preco, quantidade)

    # Adiciona o produto à lista estoque
    estoque.append(produto)

    print("\n✅ Produto cadastrado com sucesso!\n")                 # Confirmação


# Função para listar todos os produtos cadastrados
def listar_produtos():
    if not estoque:                                                # Se a lista estiver vazia
        print("\n⚠ Nenhum produto cadastrado.\n")                 
    else:
        print("\n--- Produtos cadastrados ---")
        for p in estoque:                                          # Percorre todos os produtos na lista
            p.mostrar_produto()                                    # Mostra cada produto
        print()


# Função para remover produto pelo código
def remover_produto():
    codigo = input("Digite o código do produto que deseja remover: ") # Pede o código
    for p in estoque:                                                 # Percorre a lista de produtos
        if p.codigo == codigo:                                        # Se encontrar o código
            estoque.remove(p)                                         # Remove o produto da lista
            print(f"\n🗑 Produto {codigo} removido com sucesso!\n")   
            return                                                    # Sai da função após remover
    print("\n❌ Produto não encontrado.\n")                           # Se não achou, mostra erro


# -------- Menu principal --------
while True:
    # Mostra as opções para o usuário
    print("===== MENU ESTOQUE =====")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Remover produto")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")   # Lê a escolha do usuário

    # Chama a função correspondente à opção escolhida
    if opcao == "1":
        cadastrar_produto()
    elif opcao == "2":
        listar_produtos()
    elif opcao == "3":
        remover_produto()
    elif opcao == "4":                     # Se escolher "Sair"
        print("Saindo do sistema...")      
        break                              # Encerra o laço (finaliza o programa)
    else:
        print("⚠ Opção inválida! Tente novamente.\n")   # Caso o usuário digite número errado
