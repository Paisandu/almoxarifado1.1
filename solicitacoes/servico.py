# solicitacoes/servico.py — regras de abertura, consulta e andamento dos pedidos
from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as produtos_repo
from solicitacoes import repositorio as repo
from solicitacoes.solicitacao import SolicitacaoCompra

# Abre um pedido novo: confere permissão, supervisor e itens, depois guarda
def abrir(quem, itens: list[dict]):
    if not quem.pode("abrir_pedido"):
        raise proibido("Você não tem permissão para abrir solicitações.")

    if not itens:
        raise recusado("A solicitação precisa ter pelo menos um item.")

    if quem.supervisor is None:
        raise recusado("Você não tem supervisor cadastrado para aprovar o pedido.")

    # Confere todos os itens antes de gastar um número de pedido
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

# Consulta um pedido pelo número
def buscar(quem, numero: str):
    pedido = repo.buscar(numero)
    if pedido is None:
        raise nao_encontrado("Solicitação não encontrada.")
    return pedido.para_dicionario()

# Aprova: a classe devolve o motivo em texto quando recusa, e aqui vira erro 422
def aprovar(quem, numero: str):
    pedido = repo.buscar(numero)
    if pedido is None:
        raise nao_encontrado("Solicitação não encontrada.")

    erro = pedido.aprovar(quem)
    if erro:
        raise recusado(erro)

    return pedido.para_dicionario()

# Avança a etapa da compra: a classe confere se é o almoxarifado e devolve o motivo se recusar
def avancar(quem, numero: str):
    pedido = repo.buscar(numero)
    if pedido is None:
        raise nao_encontrado("Solicitação não encontrada.")

    erro = pedido.avancar(quem)
    if erro:
        raise recusado(erro)

    return pedido.para_dicionario()