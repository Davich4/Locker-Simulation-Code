import random
from datetime import datetime

#from configuracao_systema_json_Updated import salvar_recibo_json

class Locker:
    cls_id = 0
    cls_tamanhos = {"P": 10, "M": 5, "G": 3}

    # def __init__(self, ident: int, tamanho: str) -> None:
    def __init__(self) -> None:
        """
        Inicializa um locker com seu identificador e tamanho.

        Args:
            ident (int): Identificador único do locker.
            tamanho (str): Tamanho do locker ('P', 'M', 'G').
        """
        self.__id = self.incremento_id()
        self.__tamanho = self.definir_tamanho()
        self.__disponivel = True
        self.__senha_random = None
        self.__apartamento = None
        self.__data_retirada = None

    # def __init__(self, tamanho: str) -> None:
    #     """
    #     Inicializa um locker com seu identificador e tamanho.
    #
    #     Args:
    #         ident (int): Identificador único do locker.
    #         tamanho (str): Tamanho do locker ('P', 'M', 'G').
    #     """
    #     self.__id = self.incremento_id()
    #     self.__tamanho = tamanho
    #     self.__disponivel = True
    #     self.__senha_random = None
    #     self.__apartamento = None

    @classmethod
    def incremento_id(cls) -> int:
        """Incrementa o id único para o locker."""
        cls.cls_id += 1
        return cls.cls_id

    @classmethod
    def definir_tamanho(cls):
        """Define os tamanhos com base nomenor número de locker criados."""
        key_menos_usado = min(cls.cls_tamanhos, key=cls.cls_tamanhos.get)
        cls.cls_tamanhos[key_menos_usado] += 1
        return key_menos_usado

    @property
    def id(self):
        """Retorna o identificador do locker."""
        return self.__id

    def esta_disponivel(self):
        """Verifica se o locker está disponível."""
        return self.__disponivel

    def tamanho_certo(self, tamanho: str) -> bool:
        """
        Verifica se o locker é do tamanho desejado.

        Args:
            tamanho (str): Tamanho desejado ('P', 'M', 'G').

        Returns:
            bool: True se o tamanho corresponder, False caso contrário.
        """
        return self.__tamanho == tamanho

    def indisponibilizar(self, apartamento: str) -> None:
        """
        Torna o locker indisponível e associa a um apartamento.

        Args:
            apartamento (str): Número do apartamento.
        """
        self.__disponivel = False
        self.__apartamento = apartamento
        self.__senha_random = str(random.randint(1000, 9999))
        print("\nEnviando mensagem...")
        print(f"Nova entrega disponível! Apt: {apartamento} - Senha: {self.__senha_random}")

    @property
    def senha_random(self):
        """Retorna a senha gerada para retirada do pacote."""
        return self.__senha_random

    @property
    def apartamento(self):
        """Retorna o número do apartamento associado ao locker."""
        return self.__apartamento

    @property
    def tamanho(self):
        """Retorna o tamanho do locker."""
        return self.__tamanho
    
    def disponibilizar(self):
        """
        Torna o locker disponível novamente após a retirada do pacote.
        """
        self.__data_retirada = datetime.now().strftime("%d/%m/%Y")
        
        self.__recibo = {
            "senha": self.__senha_random,
            "apartamento": self.__apartamento,
            "data_retirada": self.__data_retirada
        }

        self.__disponivel = True
        self.__apartamento = None
        self.__senha_random = None
        print("Locker Aberto. Retire sua encomenda.")
        input("Feche a porta e pressione Enter.")
        print("Locker liberado.")

    @property
    def recibo(self):
        return getattr(self, "_Locker__recibo", None)
