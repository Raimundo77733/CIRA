import requests


def verificar_cep(cep: str) -> None:
    if len(cep) != 8 or not cep.isdigit():
        raise ValueError("CEP deve ter 8 dígitos")


def consultar_cep(cep: str) -> dict[str, str] | None:
    verificar_cep(cep)
    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Request error: {e}")
        return None

    data: dict[str, str] = response.json()

    if data.get("erro"):
        return None

    return data


class Endereco:
    def __init__(
        self,
        cep:          str,
        numero:       str,
        complemento:  str | None,
    ) -> None:
        
        data = consultar_cep(cep)
        if not data:
            raise ValueError("A busca não retornou resultados de cep para esse número")
        
        self._aplicar_dados(data)
        self._numero:     str = numero
        self.complemento: str | None = complemento
        

    def __str__(self) -> str:
        endereco = f"{self.logradouro}, {self.numero}"
        if self.complemento:
            endereco += f" - {self.complemento}"
        return (
            f"{endereco}\n"
            f"{self.bairro} - {self.cidade}/{self.uf}\n"
            f"CEP: {self._cep}"
        )
    
    def _aplicar_dados(self,data) -> None:
        self.bairro = data["bairro"]
        self.cidade = data["localidade"]
        self.uf = data["uf"]
        self.logradouro = data["logradouro"]
        self._cep = data["cep"]

    @property
    def cep(self) -> str:
        return self._cep

    @cep.setter
    def cep(self, cep: str) -> None:
        data = consultar_cep(cep)
        if not data:
            raise ValueError("A busca não retornou resultados de cep para esse número")

        self._aplicar_dados(data)

    @property
    def numero(self) -> str:
        return self._numero

    @numero.setter
    def numero(self, novo_numero: str) -> None:
        if not novo_numero.isdigit():
            raise ValueError("Número deve conter apenas dígitos")
        self._numero = novo_numero