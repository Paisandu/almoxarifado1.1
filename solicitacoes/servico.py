
from api.erros import nao_encontrado, proibido, recusado
from produto import repositorio as produtos_repo
from solicitacoes import repositorio as repo
from solicitacoes.solicitacao import SolicitacaoCompra

def criar(quem, itens: list[dict]):
    if not quem.pode("abrir_pedido"):
        raise proibido("Você não tem permissão para abrir solicitações.")

    if quem.supervisor is None:
        raise recusado("Seu cadastro não tem supervisor.")

    if len(itens) == 0:                 
        raise recusado("Inclua pelo menos um item.")

    itens_validos = []
    for item in itens:
        produto = produtos_repo.buscar(item["codigo"])
        if produto is None:
            raise nao_encontrado(f"Produto {item['codigo']} não encontrado.")
        if item["quantidade"] <= 0:
            raise recusado("A quantidade precisa ser maior que zero.")
        itens_validos.append((produto, item["quantidade"]))

    unidade = produtos_repo.almoxarifado().unidade
    pedido = SolicitacaoCompra(repo.proximo_numero(), unidade, quem.matricula, quem.supervisor)

    for produto, quantidade in itens_validos:
        erro = pedido.adicionar_item(produto.codigo, produto.nome, quantidade)
        if erro:
            raise recusado(erro)

    repo.salvar(pedido)
    return pedido.para_dicionario()


def buscar(quem, numero: str):
    pedido = repo.buscar(numero)
    if pedido is None:
        raise nao_encontrado("Solicitação não encontrada.")
    return pedido.para_dicionario()

def aprovar(quem, numero: str):
    pedido = repo.buscar(numero)
    if pedido is None:
        raise nao_encontrado("Solicitação não encontrada.")

   
    erro = pedido.aprovar(quem)
    if erro:
        raise recusado(erro)
    
    repo.atualizar(pedido)          
    return pedido.para_dicionario()

def reprovar(quem, numero: str, motivo: str):
    pedido = repo.buscar(numero)
    if pedido is None:
        raise nao_encontrado("Solicitação não encontrada.")

    erro = pedido.reprovar(quem, motivo)
    if erro:
        raise recusado(erro)

    repo.atualizar(pedido)         
    return pedido.para_dicionario()

# Avança a etapa da compra
def avancar(quem, numero: str):
    pedido = repo.buscar(numero)
    if pedido is None:
        raise nao_encontrado("Solicitação não encontrada.")

    erro = pedido.avancar(quem)
    if erro:
        raise recusado(erro)

    repo.atualizar(pedido)          
    return pedido.para_dicionario()


def cancelar(quem, numero: str, motivo: str):
    pedido = repo.buscar(numero)
    if pedido is None:
        raise nao_encontrado("Solicitação não encontrada.")

    erro = pedido.cancelar(quem, motivo)
    if erro:
        raise recusado(erro)

    repo.atualizar(pedido)          
    return pedido.para_dicionario()