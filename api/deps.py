from typing import Annotated
from fastapi import Depends


class UsuarioFake:
    def __init__(self, nome="Teste", permissoes=None):
        self.nome = nome
        self.permissoes = permissoes or {"ver_produtos", "movimentar_estoque"}

    def pode(self, permissao: str) -> bool:
        return permissao in self.permissoes


def obter_usuario_atual():
    return UsuarioFake()


UsuarioAtual = Annotated[UsuarioFake, Depends(obter_usuario_atual)]