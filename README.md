# Sistema de Controle de Estoque — Almoxarifado

- **Autor:** Cauã Andrade Velho
- **Turma:** Técnico em Desenvolvimento de Sistemas (SENAI) Noturno

## Sobre o Projeto
Sistema de controle de estoque em Python com uma API (FastAPI) na frente das classes: ele gerencia produtos, usuários, papéis, permissões e solicitações de compra, e responde em JSON para o front-end em Angular.

## Estrutura de Pastas
- `main.py`: liga as rotas dos três assuntos e sobe a API.
- `api/`: `deps.py` (lê o token e entrega o usuário logado) e `erros.py` (erros 403, 404 e 422).
- `produtos/`: classes `produto.py` e `almoxarifado.py`, mais `repositorio.py` (guarda os dados), `servico.py` (permissões e regras de entrada e saída do estoque) e `rotas.py` (endereços da API).
- `usuarios/`: papéis e permissões (`papeis.py`), a classe `usuarios.py`, o controle de acesso e o login da API (`repositorio.py`, `servico.py`, `rotas.py`).
- `solicitacoes/`: a classe `solicitacao.py` do pedido de compra, mais `repositorio.py`, `servico.py` e `rotas.py`.
- `testes/`: scripts de teste das classes e o `teste_api.py`, que chama a API sem abrir o navegador.

## Como subir a API
Na pasta do projeto, instale as bibliotecas e suba o servidor:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Depois abra `http://localhost:8000/docs` no navegador para ver todas as rotas.

## Como rodar o teste
Na pasta do projeto, rode:

```bash
python -m testes.teste_api
```

Os testes das classes continuam disponíveis:

```bash
python -m testes.teste_almoxarifado
python -m testes.teste_usuario
python -m testes.teste_controle_acesso
python -m testes.teste_solicitacao