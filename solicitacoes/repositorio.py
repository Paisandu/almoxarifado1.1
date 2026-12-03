from datetime import date
from banco.conexao import conectar
from solicitacoes.solicitacao import SolicitacaoCompra

_COLUNAS = ("SELECT numero, unidade, solicitante, supervisor, status " "FROM solicitacoes")

def proximo_numero():

    ano = str(date.today().year)

    with conectar() as conexao:

        with conexao.cursor() as cursor:

            cursor.execute("SELECT MAX(numero) FROM solicitacoes "

                           "WHERE numero LIKE %s", (ano + "-%",))

            ultimo = cursor.fetchone()[0]
    if ultimo is None:                       # nenhum pedido neste ano
        sequencia = 1
    else:                                    # "2026-0002" → 2 → 3
        sequencia = int(ultimo.split("-")[1]) + 1
    return ano + "-" + str(sequencia).zfill(4)


def _montar(cursor, linha):
    cursor.execute("SELECT codigo, nome, quantidade FROM solicitacao_itens "

                   "WHERE numero = %s ORDER BY ordem", (linha["numero"],))
    itens = cursor.fetchall()
    cursor.execute("SELECT status, quem, nota FROM solicitacao_historico " 
                   "WHERE numero = %s ORDER BY ordem", (linha["numero"],))
    historico = cursor.fetchall()
    return SolicitacaoCompra.do_banco(linha, itens, historico)

def buscar(numero):
    with conectar() as conexao:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute(_COLUNAS + " WHERE numero = %s", (numero,))
            linha = cursor.fetchone()
            if linha is None:
                return None
            return _montar(cursor, linha)
def buscar(numero):
    with conectar() as conexao:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute(_COLUNAS + " WHERE numero = %s", (numero,))
            linha = cursor.fetchone()
            if linha is None:
                return None
            return _montar(cursor, linha)

def listar():
    pedidos = []
    with conectar() as conexao:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute(_COLUNAS + " ORDER BY numero DESC")
            linhas = cursor.fetchall()
            for linha in linhas:
                pedidos.append(_montar(cursor, linha))
    return pedidos
def _gravar_historico(cursor, pedido, ja_gravadas):

    for posicao in range(ja_gravadas, len(pedido.historico)):

        h = pedido.historico[posicao]

        cursor.execute("INSERT INTO solicitacao_historico "

                       "(numero, ordem, status, quem, nota) "

                       "VALUES (%s, %s, %s, %s, %s)",

                       (pedido.numero, posicao + 1,

                        h["status"], h["quem"], h["nota"]))

def salvar(pedido):
    with conectar() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute("INSERT INTO solicitacoes "
                           "(numero, unidade, solicitante, supervisor, status) "
                           "VALUES (%s, %s, %s, %s, %s)",
                           (pedido.numero, pedido.unidade, pedido.solicitante,
                            pedido.supervisor, pedido.status))
            for posicao, item in enumerate(pedido.itens):
                cursor.execute("INSERT INTO solicitacao_itens "
                               "(numero, ordem, codigo, nome, quantidade) "
                               "VALUES (%s, %s, %s, %s, %s)",
                               (pedido.numero, posicao + 1, item["codigo"],
                                item["nome"], item["quantidade"]))
            _gravar_historico(cursor, pedido, 0)
        conexao.commit()          

def atualizar(pedido):
    with conectar() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute("UPDATE solicitacoes SET status = %s WHERE numero = %s",
                           (pedido.status, pedido.numero))
            cursor.execute("SELECT COUNT(*) FROM solicitacao_historico " "WHERE numero = %s", (pedido.numero,))
            ja_gravadas = cursor.fetchone()[0]
            _gravar_historico(cursor, pedido, ja_gravadas)
        conexao.commit()
