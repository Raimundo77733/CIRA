from abc import ABC, abstractmethod

from cira.domain import AvaliacaoExemplar


class Repository(ABC):
    @abstractmethod
    def salvar(              
        self,            
        titulo:           str,                      
        subtitulo:        str,          
        sinopse:          str,            
        autor:            str,      
        edicao:           int,             
        ano_publicacao:   int,      
        local_publicacao: str,   
        idioma:           str,
        avaliacoes:       tuple[AvaliacaoExemplar, ...],          
        nota_avaliacao:   float,      
    ) -> dict:
        pass
    
    @abstractmethod
    def listar(self) -> list[dict]:
        pass

    @abstractmethod
    def listar_por_id(self, id: int) -> dict:
        pass