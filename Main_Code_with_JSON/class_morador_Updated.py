
class Usuario_Master:
    """""

    Atributos:
        nome (str): Nome do usuário.
        apartamento (str): Número do apartamento do usuário.
        senha_universal (str): Senha exclusiva do síndico.
    """

    def __init__(self, nome: str, apartamento: str, senha: str = "0000") -> None:
        """
        Inicializa um usuário mestre no sistema.

        Args:
            nome (str): Nome do usuário.
            apartamento (str): Número do apartamento do usuário.
            senha (str, opcional): Senha universal, usada apenas pelo síndico.
        """
        self.__nome = nome
        self._apartamento = apartamento
        if isinstance(self, Sindico):
            self.__senha_universal = senha

    def identificar_usuario(self):
        """Método genérico para identificar o usuário."""
        return f"Usuário: {self.__nome} - Apt: {self._apartamento}"

class Sindico(Usuario_Master):
    """
     Classe que representa o síndico do condomínio, herdando de `Usuario_Master`.
     """

    def __init__(self, nome: str, apartamento: str, senha: str = "0000") -> None:
        super().__init__(nome, apartamento)
        self.__senha_universal = senha

    #decorador property para acesso facil e seguro a senha universal 
    @property
    def senha_universal(self):
        return self.__senha_universal

    def identificar_usuario(self):
        return f"Síndico: {self._Usuario_Master__nome} - Apt: {self._apartamento}"


class Morador(Usuario_Master):
    """
    Classe que representa um morador do condomínio, herdando de `Usuario_Master`.

    Atributos:
        senha_geral (str): Senha exclusiva do morador.
    """

    def __init__(self, nome: str, apartamento: str, senha_geral: str) -> None:
        """
        Inicializa um morador do sistema.

        Args:
            nome (str): Nome do morador.
            apartamento (str): Número do apartamento do morador.
            senha_geral (str): Senha exclusiva do morador.
        """
        super().__init__(nome, apartamento)
        self.__senha_geral = senha_geral

    def identificar_usuario(self):
        """Método Específico para o usuário Morador."""
        return f"Inquilino: {self.__nome} - Apt: {self._apartamento}"

    @property
    def apt(self) -> str:
        """Retorna o apartamento associado ao morador."""
        return self._apartamento
        # return self._Usuario_Master__apartamento

    @apt.setter
    def apt(self, apt: str) -> None:
        """Define o apartamento do morador."""
        self._apartamento = apt



