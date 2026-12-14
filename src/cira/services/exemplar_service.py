from cira.domain import Exemplar
from cira.repository import Repository
from cira.services import Service


class ExemplarService(Service):
    def __init__(
        self, 
        repository: Repository,
    ):
        super().__init__(repository)
    
    def salvar(self, data) -> dict:
        exemplar = Exemplar.from_dict(data)

        return {
            "messagem": "Exemplar cadastrado!",
            "exemplar cadastrado": self.repository.salvar(              
                titulo              = exemplar.titulo,           
                subtitulo           = exemplar.subtitulo,
                sinopse             = exemplar.sinopse,
                autor               = exemplar.autor,
                edicao              = exemplar.edicao,
                ano_publicacao      = exemplar.ano_publicacao,
                local_publicacao    = exemplar.local_publicacao,
                idioma              = exemplar.idioma,
                avaliacoes          = exemplar.avaliacoes,
                nota_avaliacao      = exemplar.nota_avaliacao,
            )
        }
    
    def listar(self) -> dict:
        return {
            "messagem": "Lista de exemplares obtida!",
            "exemplares": self.repository.listar()
        }