from cira.services import Service
from cira.domain import AvaliacaoExemplar, Exemplar

lista_exemplares = []

class ExemplarService(Service):
    def __init__(
        self, 
        repository: Repository,
    ):
        super().__init__(repository)
    
    def salvar(self, data) -> dict:
        exemplar = Exemplar.from_dict(data)

        return {
            "menssagem": "Exemplar cadastrado com sucesso!",
            "exemplar_cadastrado": self.repository.salvar(              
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
            "menssagem": "Lista de exemplares obtida!",
            "exemplares": self.repository.listar()
        }

    def listar_por_id(self, id) -> dict:
        pass