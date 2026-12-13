from abc import ABC, abstractmethod

class Repository(ABC):
    @abstractmethod
    def salvar(self) -> dict:
        pass
    
    @abstractmethod
    def listar(self) -> list[dict]:
        pass

    @abstractmethod
    def listar_por_id(self, id: int) -> dict:
        pass