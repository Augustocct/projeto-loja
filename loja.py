# Categorias fixas
categorias_roupas = ("Camiseta", "Calça", "Jaqueta", "Vestido")
categorias_acessorios = ("Boné", "Cinto", "Bolsa", "Pulseira")

# Classe base
class Produto:
    def __init__(self, nome, preco):
        self._nome = nome
        self._preco = preco

    @property
    def nome(self):
        return self._nome

    @property
    def preco(self):
        return self._preco

    @preco.setter
    def preco(self, valor):
        if valor < 0:
            raise ValueError("Preço não pode ser negativo")
        self._preco = valor


# Subclasse roupa
class Roupa(Produto):
    def __init__(self, nome, preco, categoria, tamanho):
        super().__init__(nome, preco)
        if categoria not in categorias_roupas:
            raise ValueError("Categoria inválida")
        self.categoria = categoria
        self.tamanho = tamanho


# Subclasse acessório
class Acessorio(Produto):
    def __init__(self, nome, preco, categoria, material):
        super().__init__(nome, preco)
        if categoria not in categorias_acessorios:
            raise ValueError("Categoria inválida")
        self.categoria = categoria
        self.material = material


# Lista para guardar os produtos
estoque = []


# Funções principais
def cadastrar_roupa():
    try:
        nome = input("Nome da roupa: ")
        preco = float(input("Preço: "))
        print("Categorias:", categorias_roupas)
        categoria = input("Categoria: ")
        tamanho = input("Tamanho (P/M/G): ")
        roupa = Roupa(nome, preco, categoria, tamanho)
        estoque.append(roupa)
        print("Roupa cadastrada com sucesso!")
    except Exception as e:
        print("Erro:", e)


def cadastrar_acessorio():
    try:
        nome = input("Nome do acessório: ")
        preco = float(input("Preço: "))
        print("Categorias:", categorias_acessorios)
        categoria = input("Categoria: ")
        material = input("Material: ")
        acessorio = Acessorio(nome, preco, categoria, material)
        estoque.append(acessorio)
        print("Acessório cadastrado com sucesso!")
    except Exception as e:
        print("Erro:", e)


def listar_produtos():
    if not estoque:
        print("Estoque vazio.")
        return
    for i, p in enumerate(estoque, 1):
        if isinstance(p, Roupa):
            print(f"{i}. Roupa: {p.nome}, {p.categoria}, Tam: {p.tamanho}, R$ {p.preco:.2f}")
        else:
            print(f"{i}. Acessório: {p.nome}, {p.categoria}, Material: {p.material}, R$ {p.preco:.2f}")


def consultar_produto():
    nome = input("Nome do produto: ")
    for p in estoque:
        if p.nome.lower() == nome.lower():
            print("Produto encontrado:")
            if isinstance(p, Roupa):
                print(f"Roupa: {p.nome}, {p.categoria}, Tam: {p.tamanho}, R$ {p.preco:.2f}")
            else:
                print(f"Acessório: {p.nome}, {p.categoria}, Material: {p.material}, R$ {p.preco:.2f}")
            return
    print("Produto não encontrado.")


def editar_preco():
    nome = input("Nome do produto para editar: ")
    for p in estoque:
        if p.nome.lower() == nome.lower():
            try:
                novo = float(input("Novo preço: "))
                p.preco = novo
                print("Preço atualizado!")
            except Exception as e:
                print("Erro:", e)
            return
    print("Produto não encontrado.")


def excluir_produto():
    nome = input("Nome do produto para excluir: ")
    for p in estoque:
        if p.nome.lower() == nome.lower():
            estoque.remove(p)
            print("Produto removido.")
            return
    print("Produto não encontrado.")


# Menu principal
def menu():
    while True:
        print("\n--- Loja de Roupas ---")
        print("1 - Cadastrar Roupa")
        print("2 - Cadastrar Acessório")
        print("3 - Listar Produtos")
        print("4 - Consultar Produto")
        print("5 - Editar Preço")
        print("6 - Excluir Produto")
        print("0 - Sair")
        op = input("Opção: ")

        if op == "1":
            cadastrar_roupa()
        elif op == "2":
            cadastrar_acessorio()
        elif op == "3":
            listar_produtos()
        elif op == "4":
            consultar_produto()
        elif op == "5":
            editar_preco()
        elif op == "6":
            excluir_produto()
        elif op == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")


# Execução
if __name__ == "__main__":
    menu()
