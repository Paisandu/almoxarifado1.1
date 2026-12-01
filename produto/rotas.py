#produtos/rotas.py - rotas da API para movimentação de estoque
from fastapi import APIRouter
from pydantic import BaseModel
from api.deps import UsuarioAtual
from produto import servico

router = APIRouter(prefix="/produtos", tags=["Produtos e estoque"])


#formato do corpo da requisição de entrada e saída
class QuantidadeEntrada(BaseModel):
    quantidade: int


@router.get("", summary="Listar o estoque")
def listar(quem: UsuarioAtual):
    return servico.listar(quem)


#rota POST para dar entrada em um produto pelo código
@router.post("/{codigo}/entrada", summary="Registrar entrada no estoque")
def entrada(codigo: str, dados: QuantidadeEntrada, quem: UsuarioAtual):
    return servico.entrada(quem, codigo, dados.quantidade)


#rota POST para dar saída em um produto pelo código
@router.post("/{codigo}/saida", summary="Registrar saída no estoque")
def saida(codigo: str, dados: QuantidadeEntrada, quem: UsuarioAtual):
    return servico.saida(quem, codigo, dados.quantidade)