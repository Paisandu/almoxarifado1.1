from solicitacoes.solicitacao import SolicitacaoCompra
from usuarios.usuario import Usuario

#usuários de teste com perfis diferentes
ana = Usuario("1001", "Ana Souza", "senai123", ["solicitante"], supervisor="1002")
bruno = Usuario("1002", "Bruno Lima", "senai123", ["supervisor", "solicitante"])
carla = Usuario("1003", "Carla Mendes", "senai123", ["almoxarifado"])
eva = Usuario("1005", "Eva Ramos", "senai123", ["supervisor"])

#fluxo principal: cria pedido, adiciona item válido/inválido, aprova e avança etapas
pedido = SolicitacaoCompra("2026-0001", "Lages", ana.matricula, ana.supervisor)
print("Status inicial:", pedido.status)

print("=== Itens ===")
print(pedido.adicionar_item("P002", "Óculos de proteção", 20))
print(pedido.adicionar_item("P003", "Broca 8 mm", 0))
print("Itens:", len(pedido.itens))