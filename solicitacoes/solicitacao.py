AGUARDANDO = "aguardando_aprovacao"
REPROVADO = "sem_aprovacao_gestor"
SOLICITADO = "solicitado"  #já passou pelo supervisor e foi pra compras
RECEBIDO = "recebido"
ENTREGUE = "entregue"
CANCELADO = "cancelado"

#sequência normal depois que aprova
ANDAMENTO = [SOLICITADO, RECEBIDO, ENTREGUE]

#status finais, não muda mais depois disso
ENCERRADOS = [ENTREGUE, CANCELADO]


class SolicitacaoCompra:
    #cria o pedido já começando em aguardando_aprovacao e salvando o primeiro registro
    def __init__(self, numero, unidade, solicitante, supervisor):
        self.numero = numero
        self.unidade = unidade
        self.solicitante = solicitante  #matrícula de quem abriu
        self.supervisor = supervisor    #matrícula de quem pode aprovar/reprovar
        self.itens = []
        self.status = AGUARDANDO
        self.historico = []
        self._registrar(solicitante, "Solicitação aberta")

    #anota cada ação no histórico do pedido
    def _registrar(self, quem, nota):
        self.historico.append({
            "status": self.status,
            "quem": quem,
            "nota": nota,
        })

    #só deixa adicionar item enquanto ainda tá aguardando e quantidade > 0
    def adicionar_item(self, codigo, nome, quantidade):
        if self.status != AGUARDANDO:
            return "Depois de aprovada, a solicitação não recebe itens novos."
        if quantidade <= 0:
            return "A quantidade precisa ser maior que zero."
        self.itens.append({
            "codigo": codigo,
            "nome": nome,
            "quantidade": quantidade,
        })
        return None

    #confere supervisor certo, status aguardando e se tem pelo menos 1 item
    def aprovar(self, usuario):
        if not usuario.pode("aprovar_pedido") or usuario.matricula != self.supervisor:
            return "Só o supervisor desta solicitação pode aprová-la."
        if self.status != AGUARDANDO:
            return "Só dá para aprovar o que está aguardando aprovação."
        if len(self.itens) == 0:
            return "A solicitação não tem itens."
        self.status = SOLICITADO
        self._registrar(usuario.matricula, "Aprovada")
        return None

    #mesma trava de supervisor e status, mas exige motivo preenchido pra reprovar
    def reprovar(self, usuario, motivo):
        if not usuario.pode("aprovar_pedido") or usuario.matricula != self.supervisor:
            return "Só o supervisor desta solicitação pode reprová-la."
        if self.status != AGUARDANDO:
            return "Só dá para reprovar o que está aguardando aprovação."
        if motivo is None or motivo.strip() == "":
            return "Informe o motivo da reprovação."
        self.status = REPROVADO
        self._registrar(usuario.matricula, motivo.strip())
        return None

    #só almoxarifado avança as etapas na lista ANDAMENTO até chegar em entregue
    def avancar(self, usuario):
        if not usuario.pode("andamento_pedido"):
            return "Só o almoxarifado mexe no andamento da compra."
        if self.status not in ANDAMENTO or self.status == ENTREGUE:
            return "Esta solicitação não está em andamento."
        posicao = ANDAMENTO.index(self.status)
        self.status = ANDAMENTO[posicao + 1]
        self._registrar(usuario.matricula, "Etapa concluída")
        return None

    #almoxarifado cancela qualquer pedido aberto, quem abriu só antes de aprovar
    def cancelar(self, usuario, motivo):
        if self.status in ENCERRADOS:
            return "Esta solicitação já está encerrada."

        eh_almoxarifado = usuario.pode("cancelar_pedido")
        eh_solicitante = usuario.matricula == self.solicitante

        if not eh_almoxarifado:
            if not eh_solicitante:
                return "Só quem abriu ou o almoxarifado pode cancelar."
            if self.status not in (AGUARDANDO, REPROVADO):
                return "Depois de aprovada, só o almoxarifado pode cancelar."

        self.status = CANCELADO
        self._registrar(usuario.matricula, motivo)
        return None

    #monta o dict com as 7 chaves pedidas na atividade
    def para_dicionario(self):
        return {
            "numero": self.numero,
            "unidade": self.unidade,
            "solicitante": self.solicitante,
            "supervisor": self.supervisor,
            "status": self.status,
            "itens": self.itens,
            "historico": self.historico,
        }
    @classmethod
    def do_banco(cls, linha, itens, historico):
        pedido = cls(
            linha["numero"],
            linha["unidade"],
            linha["solicitante"],
            linha["supervisor"],
        )
        pedido.status = linha["status"]
        pedido.itens = itens
        pedido.historico = historico
        return pedido
