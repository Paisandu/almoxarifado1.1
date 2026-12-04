#produtos/servico.py - regras de produtos e estoque
from api.erros import nao_encontrado, proibido, recusado
from produto import repositorio as repo


#qualquer pessoa logada vê o estoque
def listar(quem):
    if not quem.pode("ver_produtos"):
        raise proibido()
    return repo.almoxarifado().listar()


#registra entrada no estoque se tiver permissão, quantidade válida e produto existente
def entrada(quem, codigo, qtd):
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")
    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")
    if not repo.almoxarifado().entrada(codigo, qtd):
        raise nao_encontrado("Produto não encontrado.")
    produto = repo.buscar(codigo)
    return produto.listar_produtos()


#registra saída no estoque conferindo permissão, produto e saldo
def retirada(quem, codigo, qtd):
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")
    produto = repo.buscar(codigo)
    if produto is None:
        raise nao_encontrado("Produto não encontrado.")
    if not produto.saida(qtd):
        raise recusado("Saldo insuficiente: há " + str(produto.quantidade) + " em estoque.")
    return produto.listar_produtos()

def saida(quem, codigo, qtd):
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")
    produto = repo.buscar(codigo)
    if produto is None:
        raise nao_encontrado("Produto não encontrado.")
    if not produto.retirada(qtd):
        raise recusado(f"Saldo insuficiente: há {str(produto.quantidade)} em estoque.")
    return repo.atualizar(produto)