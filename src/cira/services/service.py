from abc import ABC, abstractmethod

from cira.repository import Repository


class Service(ABC):
    def __init__(
        self, 
        repository: Repository,
    ):
        if not isinstance(repository, Repository):
            raise TypeError("O atributo repository deve ser da classe Repository")

        self.repository = repository

    @abstractmethod
    def salvar(self, data):
        pass
    
    @abstractmethod
    def listar(self):
        pass