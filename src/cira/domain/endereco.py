import requests


def verificar_cep(cep):
    if len(cep) != 8 or not cep.isdigit():
        raise ValueError("CEP deve ter 8 dígitos")


def consultar_cep(cep):
    verificar_cep(cep)
    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Request error: {e}")
        return None

    data = response.json()

    if data.get("erro"):
        return None

    return data


class Endereco:
    def __init__(self,cep,numero,complemento):
        self.data= consultar_cep(cep)
        if not self.data: raise ValueError("A busca não retornou resultados de cep para esse número")
        self.bairro = self.data['bairro']
        self.cidade = self.data['localidade']
        self.uf = self.data['uf']
        self.logradouro = self.data['logradouro']
        self._numero=numero
        self.complemento=complemento
        self._cep=self.data['cep']


    def __str__(self):
        endereco = f"{self.logradouro}, {self.numero}"
        if self.complemento:
            endereco += f" - {self.complemento}"
        return (
            f"{endereco}\n"
            f"{self.bairro} - {self.cidade}/{self.uf}\n"
            f"CEP: {self._cep}"
        )

    @property
    def cep(self):
        return self._cep
    @cep.setter
    def cep(self,cep):
        verificar_cep(cep)
        data= consultar_cep(cep)
        if data: self.data=data
        self.bairro = self.data['bairro']
        self.cidade = self.data['localidade']
        self.uf = self.data['uf']
        self.logradouro = self.data['logradouro']


    @property
    def numero(self):
        return self._numero
    @numero.setter
    def numero(self,novo_numero):
        if not novo_numero.isdigit(): raise ValueError
        self._numero=novo_numero