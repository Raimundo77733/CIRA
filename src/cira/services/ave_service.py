from .service import Service
from cira.domain import AvaliacaoExemplar

class AveService(Service):
    def __init__(
        self, 
        repository: Repository,
    ):
        super().__init__(repository)
    
    def salvar(self, data) -> dict:
        ave = AvaliacaoExemplar.from_dict(data)

        return {
            "menssagem": "Avaliação de exemplar cadastrada com sucesso!!",
            "avaliação_de_exemplar_cadastrada": self.repository.salvar(              
                exemplar_id  = ave.exemplar_id,
                nota         = ave.nota,
                descricao    = ave.descricao
            )
        }
    
    def listar(self) -> dict:
        pass