import secrets
from usuario.papeis import papeis_validos

CREDENCIAL_INVALIDA = "Matrícula ou senha inválida."

class ControleAcesso:
    #construtor:começa sem usuários e sem ninguém logado
    def __init__(self):
        self.usuarios = []   #lista pra guardar os objetos Usuario
        self.sessoes = {}    #dicionário pra guardar o token e a matrícula do dono

    #devolve o Usuario com essa matrícula, ou None se não achar
    def buscar(self, matricula):
        for u in self.usuarios:
            if u.matricula == matricula:
                return u
        return None

    #guarda um usuário novo, False se a matrícula já existe
    def cadastrar(self, usuario):
        achado = self.buscar(usuario.matricula)
        if achado is not None:
            return False
        self.usuarios.append(usuario)
        return True

    #entrar(matricula e senha)
    def entrar(self, matricula, senha):
        usuario = self.buscar(matricula)
        #se o usuário não existe, a senha tá errada ou ele não tá ativo
        if usuario is None or not usuario.conferir_senha(senha) or usuario.situacao != "ativo":
            return None
        
        #gera tipo uma "pulseira" (token) de 32 caracteres
        token = secrets.token_hex(16)
        self.sessoes[token] = usuario.matricula
        return token

    #usuario_logado(token)
    def usuario_logado(self, token):
        #o .get() evita dar erro de KeyError se o token não existir
        matricula = self.sessoes.get(token)
        if matricula is None:
            return None
        return self.buscar(matricula)

    #sair(token)
    def sair(self, token):
        if token in self.sessoes:
            del self.sessoes[token]
            return True
        return False

    #mudar_papeis (quem, matricula e papeis)
    def mudar_papeis(self, quem, matricula, papeis):
        #confere se quem tá pedindo tem permissão de mudar papéis
        if not quem.pode("mudar_papeis"):
            return "Você não tem permissão para mudar papéis."
        
        #busca o infeliz para ver se ele existe no sistema
        alvo = self.buscar(matricula)
        if alvo is None:
            return "Usuário não encontrado."
        
        #vê se a lista de papéis veio vazia
        if not papeis:
            return "Escolha pelo menos um papel."
        
        #confere se cada papel passado realmente existe na lista oficial
        validos = papeis_validos()
        for p in papeis:
            if p not in validos:
                return f"Papel inválido: {p}"
        
        #se passou por tudo, atualiza os papéis do alvo dboa
        alvo.papeis = papeis
        return None

from usuario.controle_acesso import ControleAcesso
from usuario.usuario import Usuario

acesso = ControleAcesso()

#cadastrando a galera de teste
print("Cadastrar Ana:", acesso.cadastrar(Usuario("1001", "Ana Souza", "senai123", ["solicitante"], supervisor="1002")))
print("Cadastrar Bruno:", acesso.cadastrar(Usuario("1002", "Bruno Lima", "senai123", ["supervisor", "solicitante"])))
print("Cadastrar Diego:", acesso.cadastrar(Usuario("1004", "Diego Rocha", "senai123", ["admin"])))
print("Repetir a 1001:", acesso.cadastrar(Usuario("1001", "Outra Pessoa", "abc", ["solicitante"])))

print("Login:")
token = acesso.entrar("1001", "senai123")
print("Entrou?", token is not None)
print("Tamanho do token:", len(token))
print("Senha errada:", acesso.entrar("1001", "errada"))
print("Matrícula que não existe:", acesso.entrar("9999", "senai123"))

print("Quem está logado:")
print(acesso.usuario_logado(token).nome)
print(acesso.usuario_logado("token-inventado"))

print("Papéis:")
ana = acesso.buscar("1001")
diego = acesso.buscar("1004")
print("Ana tenta:", acesso.mudar_papeis(ana, "1001", ["admin"]))
print("Diego, papel inválido:", acesso.mudar_papeis(diego, "1001", ["chefe"]))
print("Diego, certo:", acesso.mudar_papeis(diego, "1001", ["solicitante", "almoxarifado"]))
print("Papéis da Ana:", ana.papeis)

print("Sair:")
print("Saiu?", acesso.sair(token))
print("Token depois de sair:", acesso.usuario_logado(token))




