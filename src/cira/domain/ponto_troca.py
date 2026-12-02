from inspect import ClassFoundException





class PontoTroca:
    def __init__(self,id_ponto,cod,administrador,endereco):
        self.id_ponto=id_ponto
        self.cod=cod
        self._administrador=administrador
        self._endereco=endereco
        self._trocas=[]

    def __len__(self):
        return len(self._trocas)

    def adicionar_troca(self,troca):
        self._trocas.append(troca)

    @property
    def trocas(self):
        return self._trocas.copy()

    @property
    def administrador(self):
        return self._administrador
    @administrador.setter
    def administrador(self,administrador):
        if not administrador.__class__.__name__ == "Administrador":raise ClassFoundException("A variável informada não é instância de Administrador")
        self._administrador=administrador

    @property
    def endereco(self):
        return self.endereco
    @endereco.setter
    def endereco(self,end):
        if not end.__class__.__name__ == "Endereco": raise ClassFoundException("A variável informada não é instância de Administrador")
        self._endereco = end