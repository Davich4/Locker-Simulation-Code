
from class_locker_Updated import *
from class_morador_Updated import *
from configuracao_systema_json_Updated import *

class SistemaLocker:
    """""

    Atributos:
        moradores (dict): Dicionário que mapeia IDs para objetos `Morador`.
        lockers (dict): Dicionário que mapeia IDs para objetos `Locker`.
    """

    def __init__(self) -> None:
        """Inicializa o sistema com dicionários de moradores e lockers."""
        self.__moradores = {}
        self.__lockers = {}

    def apartamento_valido(self, apartamento: str) -> bool:
        """
        Verifica se o apartamento está registrado no sistema.

        Args:
            apartamento (str): Número do apartamento.

        Returns:
            bool: True se o apartamento for válido, False caso contrário.
        """
        return any(morador.apt == apartamento for morador in self.__moradores.values())

    def existe_algum_locker_disponivel(self) -> bool:
        """
        Verifica se há lockers disponíveis.

        Returns:
            bool: True se existir ao menos um locker disponível, False caso contrário.
        """
        if any(locker.esta_disponivel() for locker in self.__lockers.values()):
            return True
        input("OPS. Não há lockers disponíveis. Pressione Enter.")
        return False

    def todos_lockers_disponiveis(self) -> None:
        """Exibe todos os lockers disponíveis no sistema."""
        print("\nLockers Disponíveis: ")
        for locker in self.__lockers.values():
            if locker.esta_disponivel():
                print(f"[{locker.id}] - {locker.tamanho}")

    def locker_disponivel(self, tamanho: str) -> Locker | None:
        """
        Retorna um locker disponível com o tamanho desejado.

        Args:
            tamanho (str): Tamanho do locker desejado ('P', 'M', 'G').

        Returns:
            Locker: Um locker disponível para uso.
            None: Se não houver lockers disponíveis.
        """
        for locker in self.__lockers.values():
            if locker.esta_disponivel() and locker.tamanho_certo(tamanho):
                print(f"Locker {locker.id} disponível.")
                print("Porta Liberada. Abra a Porta!")
                return locker
        input(f"OPS. Não há Lockers disponíveis com tamanho: {tamanho}. Pressione Enter.")
        return None

    def gerar_lockers(self) -> None:# Método Temporário
        # self.cadastrar_locker(1, Locker(1, "P"))
        # self.cadastrar_locker(2, Locker(2, "P"))
        # self.cadastrar_locker(3, Locker(3, "M"))
        # self.cadastrar_locker(4, Locker(4, "M"))
        # self.cadastrar_locker(5, Locker(5, "G"))

        for x in range(5):
            novo_locker = Locker()
            self.cadastrar_locker(novo_locker.id, novo_locker)


    def cadastrar_locker(self, id_: int, locker: Locker) -> None:
        """
        Registra um locker no sistema.

        Args:
            id_ (int): ID do locker.
            locker (Locker): Objeto locker a ser registrado.
        """
        self.__lockers[id_] = locker
        print(f"Locker {locker.id} cadastrado com sucesso!")



    def gerar_moradores(self) -> None: # Método Temporário
        self.cadastrar_morador(1, Morador("Davi", "101", "1111"))
        self.cadastrar_morador(2, Morador("Giovanna", "201", "2222"))
        self.cadastrar_morador(3, Morador("Mari", "301", "3333"))

    def cadastrar_morador(self, id_: int, novo_morador: Morador) -> None:
        """
        Registra um morador no sistema.

        Args:
            id_ (int): ID do morador.
            novo_morador (Morador): Objeto morador a ser registrado.
        """
        self.__moradores[id_] = novo_morador
        print(f"Apartamento {novo_morador.apt} cadastrado com sucesso!")

    def verificar_pacote(self, apartamento: str) -> None:
        """
        Permite que um morador verifique se há um pacote no locker para seu apartamento.
        """
        encontrou = False
        for locker in self.__lockers.values():
            if locker.apartamento == apartamento and not locker.esta_disponivel():
                print(f"\n Existe um pacote no locker {locker.id} para o apt {apartamento}.")
                print(f" Senha de retirada: {locker.senha_random}")
                encontrou = True
        if not encontrou:
            print(f"\n Nenhum pacote encontrado para o apartamento {apartamento}.")

    def retirar_pacote(self, senha_informada: str) -> None:
        """
        Permite a retirada do pacote se a senha informada for correta
        (do morador ou senha universal do síndico).
        """
        for locker in self.__lockers.values():
            if locker.senha_random == senha_informada:
                locker.disponibilizar()
                return

        # Verifica se senha é a senha universal do síndico
        if senha_informada == Sindico("Admin", "000", "0000").senha_universal:
            print("\n Senha do Sindico reconhecida.")
            lockers_com_pacote = [locker for locker in self.__lockers.values() if not locker.esta_disponivel()]
            
            if not lockers_com_pacote:
                print("Locker vazio.")
                return

            for locker in lockers_com_pacote:
                print(f" locker numero [{locker.id}] - Apt: {locker.apartamento}")

            try:
                id_escolhido = int(input("Digite o numero do locker que deseja abrir: "))
                locker = self.__lockers.get(id_escolhido)
                if locker and not locker.esta_disponivel():
                    locker.disponibilizar()
                else:
                    print("Locker inválido")
            except ValueError:
                print("numero inválido.")
            return

        input("Senha incorreta ou encomenda não encontrada. Pressione Enter para continuar.")

    def gerar_recibo(self, senha: str) -> None:
        for locker in self.__lockers.values():
            recibo = locker.recibo
            if recibo and recibo["senha"] == senha:
                print(f"Recibo de Retirada")
                print(f"Apartamento: {recibo['apartamento']}")
                print(f"Data da Retirada: {recibo['data_retirada']}")
                return
        print("Senha não encontrada ou pacote ainda não foi retirado.")


