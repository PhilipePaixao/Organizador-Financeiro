"""Estruturas de Dados: dicionário para guardar e pilha para desfazer."""

from datetime import date

# DICIONÁRIOS: guardam dados pelo número de identificação.
lancamentos = {}
contas = {}

# PILHA: o último registro de ação é o primeiro a ser desfeito.
pilha = []
contador = 0


def novo_codigo():
    global contador
    contador += 1
    return contador


def criar_lancamento(tipo, descricao, valor, categoria, data):
    codigo = novo_codigo()
    lancamentos[codigo] = {
        "id": codigo,
        "tipo": tipo,
        "descricao": descricao,
        "valor": valor,
        "categoria": categoria,
        "data": data,
    }
    return codigo


def registrar(tipo, descricao, valor, categoria, data):
    codigo = criar_lancamento(tipo, descricao, valor, categoria, data)
    pilha.append({
        "tipo": "lancamento", "id": codigo,
        "texto": "Lançou " + tipo + " · " + descricao,
    })


def agendar(descricao, valor, vencimento):
    codigo = novo_codigo()
    contas[codigo] = {
        "id": codigo, "descricao": descricao,
        "valor": valor, "vencimento": vencimento,
    }
    pilha.append({
        "tipo": "agendamento", "id": codigo,
        "texto": "Agendou conta · " + descricao,
    })


def data_da_conta(conta):
    return conta["vencimento"]


def valor_da_despesa(lancamento):
    return lancamento["valor"]


def pagar():
    if not contas:
        return

    # Paga a conta com o vencimento mais próximo.
    conta = sorted(contas.values(), key=data_da_conta)[0]
    del contas[conta["id"]]
    codigo = criar_lancamento(
        "despesa", "Conta: " + conta["descricao"],
        conta["valor"], "Contas", date.today().isoformat(),
    )
    pilha.append({
        "tipo": "pagamento", "id": codigo, "conta": conta,
        "texto": "Pagou conta · " + conta["descricao"],
    })


def desfazer():
    if not pilha:
        return

    acao = pilha.pop()  # LIFO: último a entrar, primeiro a sair.
    if acao["tipo"] == "lancamento":
        del lancamentos[acao["id"]]
    elif acao["tipo"] == "agendamento":
        del contas[acao["id"]]
    elif acao["tipo"] == "pagamento":
        del lancamentos[acao["id"]]
        conta = acao["conta"]
        contas[conta["id"]] = conta


def estado():
    # Apresenta os lançamentos do mais recente para o mais antigo.
    historico = list(lancamentos.values())
    historico.reverse()

    entradas = 0
    saidas = 0
    categorias = {}
    despesas = []

    for lancamento in historico:
        valor = lancamento["valor"]
        if lancamento["tipo"] == "receita":
            entradas += valor
        else:
            saidas += valor
            despesas.append(lancamento)
            nome = lancamento["categoria"]
            categorias[nome] = round(categorias.get(nome, 0) + valor, 2)

    # sorted() apenas organiza os dados para mostrar na tela.
    contas_ordenadas = sorted(contas.values(), key=data_da_conta)
    maiores_gastos = sorted(despesas, key=valor_da_despesa, reverse=True)[:5]
    ultimas_acoes = [acao["texto"] for acao in pilha[-3:][::-1]]

    return {
        "entradas": round(entradas, 2),
        "saidas": round(saidas, 2),
        "saldo": round(entradas - saidas, 2),
        "historico": historico,
        "categorias": categorias,
        "contas": contas_ordenadas,
        "maiores": maiores_gastos,
        "acoes": ultimas_acoes,
    }
