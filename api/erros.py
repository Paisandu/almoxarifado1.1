from fastapi import HTTPException


def proibido(mensagem="Acesso negado."):
    raise HTTPException(status_code=403, detail=mensagem)


def nao_encontrado(mensagem="Não encontrado."):
    raise HTTPException(status_code=404, detail=mensagem)


def recusado(mensagem="Operação recusada."):
    raise HTTPException(status_code=422, detail=mensagem)