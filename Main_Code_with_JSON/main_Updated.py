
from class_SystemaLocker_Updated import *
from class_retornar_Updated import *

menu = """
    +----+-----------------------------------+
    |----+   Sistema de Lockers              |
    +----+-----------------------------------+
    |  1 | Entrega                           |
    |  2 | Retirada                          |
    |  3 | Configuração                      |
    |  4 | Verificar Pacote                  |
    |  5 | Ver Recibo de Retirada            |
    |  S | Saída                             |
    +----+-----------------------------------+
    Escolha: """

menu_configuracao = """
    +----+-----------------------------------+
    |----+   Configuração                    |
    +----+-----------------------------------+
    |  1 | Cadastrar Novo Morador            |
    |  2 | Excluir Morador                   |
    |  R | Retornar                          |
    +----+-----------------------------------+
    Escolha: """


#
# submenu configuração
#cadastro de novos moradores pelo sindico
def novo_morador() -> None:
    try:
        nome = input("Digite o nome do novo morador: ").strip()
        apartamento = input("Digite o número do apartamento: ").strip()
        senha = input("Digite a senha do morador: ").strip()

        # Geração de novo ID
        novo_id = max(sistema._SistemaLocker__moradores.keys(), default=0) + 1

        # Verifica apartamento já é cadastrado
        if any(m.apt == apartamento for m in sistema._SistemaLocker__moradores.values()):
            print("Esse apartamento já está cadastrado. Não é possivel inseri-lo!")
            return

        novo = Morador(nome, apartamento, senha)
        sistema.cadastrar_morador(novo_id, novo)

    except Exception as e:
        print(f"Erro ao cadastrar morador: {e}")

# com a senha universal como atributo com o property chama ela sem problema
def autenticar_sindico() -> bool:
    senha = input("Digite a senha do síndico: ").strip()
    sindico = Sindico("Admin", "000", "0000")
    return senha == sindico.senha_universal

def excluir_morador() -> None:
    numero = input("Informe o número do apartamento do morador a ser excluído: ").strip()
    for id_, morador in list(sistema._SistemaLocker__moradores.items()):
        if morador.apt == numero:
            del sistema._SistemaLocker__moradores[id_]
            print(f"Morador do apartamento {numero} excluído com sucesso!")
            return
    print("Apartamento não encontrado.")

def retornar_menu_geral() -> None:
    raise RetornarMenu

dict_configuracao: dict[str, callable] = {
        "1": novo_morador,
        "2": excluir_morador,
        "R": retornar_menu_geral}

def submenu_configuracao() -> None:
    while True:
        try:
            opcao = input(menu_configuracao).upper()
            dict_configuracao[opcao]()
        except KeyError:
            print("Ops! Escolha incorreta! Tente novamente.")
        except RetornarMenu:
            break


#
# menugeral
def entrega() -> None:
    def ler_dados_pacote() -> str | None:
        while True:
            print("Escolha o tamanho do Pacote:")
            print("P - Pequeno")
            print("M - Médio")
            print("G - Grande")
            tam_pacote = input("Qual o tamanho do Pacote? (C-Cancela): ").upper()
            if tam_pacote in ['P', 'M', 'G']:
                return tam_pacote
            if tam_pacote == "C":
                return None

            input("OPS. Escolha uma das opções. ")

    def ler_dados_apartamento() -> str | None:
        while True:
            print("="*40)
            num_apartamento = input("Informe o Apartamento? (C-Cancela)").upper()
            if num_apartamento == "C":
                return None
            if sistema.apartamento_valido(num_apartamento):
                return num_apartamento
            input("OPS. Apartamento não encontrado. Enter")

    def ler_dados_entrega() -> tuple[str | None, str | None]:
        num_apartamento = ler_dados_apartamento()
        if num_apartamento is None:
            return None, None
        tam_pacote = ler_dados_pacote()
        return tam_pacote, num_apartamento

    def confirmar_entrega() -> bool:
        while True:
            confirmar = input("Finalizar Entrega? s/n: ").upper()
            if confirmar in ['S', 'N']:
                input("Feche a porta do Locker.")
                if confirmar == 'S':
                    return True
                return False

    if not sistema.existe_algum_locker_disponivel():
        # Caso não exista lockers disponíveis, retorne
        return

    # # então mostra os lockers disponíveis

    
    # sistema.todos_lockers_disponiveis()


    tamanho_pacote, numero_apartamento = ler_dados_entrega()
    # caso de desistência no caminhho
    if tamanho_pacote is None or numero_apartamento is None:
        return

    # locker disponível para o tamnho da entrega
    locker_disponivel = sistema.locker_disponivel(tamanho_pacote)

    # se há um locker disponível
    if locker_disponivel:
        if confirmar_entrega():
            locker_disponivel.indisponibilizar(numero_apartamento)


def verificar_pacote() -> None:
    apt = input("Digite o número do seu apartamento: ").strip()
    if sistema.apartamento_valido(apt):
        sistema.verificar_pacote(apt)
    else:
        print("Apartamento não encontrado.")

def retirada() -> None:
    senha_recebida = input("Qual a senha enviada? ").upper()
    sistema.retirar_pacote(senha_recebida)

def configuracao() -> None:
    if autenticar_sindico():
        submenu_configuracao()
    else:
        print("Senha incorreta. Acesso negado.")

def finaliza() -> None:
    print("Sistema Encerrado!")
    exit(0)

#funcao chamada para visualizar o recibo no menu
def ver_recibo():
    senha = input("Informe a senha da entrega: ").strip()
    sistema.gerar_recibo(senha)

#dicionario de escolha de opcoes no menu principal
dict_escolha: dict[str, callable] = {
    "1": entrega,
    "2": retirada,
    "3": configuracao,
    "4": verificar_pacote,
    "5": ver_recibo,
    "S": finaliza
}

def menu_geral():
    while True:
        try:
            opcao: str = input(menu).upper()
            dict_escolha[opcao]()
        except KeyError:
            print("Ops! Escolha incorreta! Tente novamente.")


def gerar_dados_para_teste() -> None:
    """Popula o dicionario com dados para teste"""
    sistema.gerar_lockers()
    sistema.gerar_moradores()

if __name__ == "__main__":
    sistema: SistemaLocker = SistemaLocker()
    # Gera dados para teste
    gerar_dados_para_teste()
    menu_geral()
