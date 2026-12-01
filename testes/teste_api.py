from fastapi.testclient import TestClient
from main import app

api = TestClient(app)


def testar_saude():
    resposta = api.get("/saude")
    print("Saúde:", resposta.status_code, resposta.json())


def testar_produtos():
    resposta = api.get("/produtos")
    print("Produtos:", resposta.status_code, resposta.json())


if __name__ == "__main__":
    testar_saude()
    testar_produtos()