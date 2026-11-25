import hashlib
import secrets
from usuario.papeis import PERMISSOES

class Usuario:
    def __init__(self, matricula, nome, senha, papeis, supervisor=None):
        #atributos que todo usuário tem no sistema
        self.matricula = matricula
        self.nome = nome
        self.papeis = papeis            
        self.supervisor = supervisor    
        self.situacao = "ativo"         
        self._sal = secrets.token_hex(8)
        self._senha_hash = self._resumir(senha)

    #gera o hash da senha misturando com o sal pra ficar seguro
    def _resumir(self, senha):
        texto = (self._sal + senha).encode("utf-8")
        return hashlib.sha256(texto).hexdigest()

    #confere se a senha digitada bate com a que tá salva no hash
    def conferir_senha(self, senha):
        return self._resumir(senha) == self._senha_hash

    #verifica se a pessoa tem um cargo específico
    def tem_papel(self, papel):
        return papel in self.papeis

    #vê se o usuário tem a permissão e se tá ativo no sistema
    def pode(self, permissao):
        if self.situacao != "ativo":
            return False  #se tiver inativo, tá cortado de fazer qualquer coisa
        for papel in self.papeis:
            if permissao in PERMISSOES.get(papel, []):
                return True
        return False

    #junta todas as permissões dos cargos do infeliz sem deixar repetir nenhuma
    def permissoes(self):
        lista = []
        for papel in self.papeis:
            for permissao in PERMISSOES.get(papel, []):
                if permissao not in lista:
                    lista.append(permissao)
        return lista

    #troca a senha se a atual estiver certa, atualizando o hash
    def trocar_senha(self, atual, nova):
        if not self.conferir_senha(atual):
            return False
        self._senha_hash = self._resumir(nova)
        return True

    #transforma os dados em dicionário (essencial pras APIs mandarem pro front)
    def para_dicionario(self):
        return {
            "matricula": self.matricula,
            "nome": self.nome,
            "papeis": self.papeis,
            "permissoes": self.permissoes(),
            "supervisor": self.supervisor,
            "situacao": self.situacao
        }

from usuario.usuario import Usuario

#criando a galera de teste
ana = Usuario("1001", "Ana Souza", "senai123", ["solicitante"], supervisor="1002")
bruno = Usuario("1002", "Bruno Lima", "senai123", ["supervisor", "solicitante"])
carla = Usuario("1003", "Carla Mendes", "senai123", ["almoxarifado"])

print("Senha:")
print("Senha certa:", ana.conferir_senha("senai123"))
print("Senha errada:", ana.conferir_senha("123456"))
print("A senha aparece?", "senai123" in str(ana.para_dicionario()))

print("Papéis:")
print("Bruno é supervisor?", bruno.tem_papel("supervisor"))
print("Ana é supervisor?", ana.tem_papel("supervisor"))

print("Permissões:")
print("Ana abre pedido?", ana.pode("abrir_pedido"))
print("Ana aprova pedido?", ana.pode("aprovar_pedido"))
print("Bruno aprova pedido?", bruno.pode("aprovar_pedido"))
print("Carla movimenta estoque?", carla.pode("movimentar_estoque"))

print("Todas as permissões:")
print("Ana:", ana.permissoes())
print("Bruno:", bruno.permissoes())

print("=== Cadastro inativo ===")
carla.situacao = "inativo"  #jogando a Carla pra inativa pra testar o bloqueio
print("Carla inativa movimenta estoque?", carla.pode("movimentar_estoque"))

print("Trocar senha:")
print("Com a atual errada:", ana.trocar_senha("errada", "nova123"))
print("Com a atual certa:", ana.trocar_senha("senai123", "nova123"))
print("Senha nova vale?", ana.conferir_senha("nova123"))

print("=== Dicionário ===")
print(bruno.para_dicionario())