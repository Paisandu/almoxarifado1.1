from produto.almoxarifado import Almoxarifado
from produto.produto import Produto

_almoxarifado = Almoxarifado("Unidade Principal")
_almoxarifado.adicionar(Produto(codigo="P001", nome="Luva de vaqueta", preco=25.0, quantidade=10, categoria="EPI", peso=0.3))
_almoxarifado.adicionar(Produto(codigo="P002", nome="Capacete", preco=40.0, quantidade=3, categoria="EPI", peso=0.5))
_almoxarifado.adicionar(Produto(codigo="P003", nome="Bota de segurança", preco=90.0, quantidade=0, categoria="EPI", peso=1.1))
_almoxarifado.adicionar(Produto(codigo="P004", nome="Óculos de proteção", preco=12.5, quantidade=8, categoria="EPI", peso=0.1))


def almoxarifado():
    return _almoxarifado


def buscar(codigo: str):
    return _almoxarifado.buscar(codigo)

def atualizar(produto):
    for p in _almoxarifado.produtos:
        if p.codigo == produto.codigo:
            p.quantidade = produto.quantidade
            return p
    return None