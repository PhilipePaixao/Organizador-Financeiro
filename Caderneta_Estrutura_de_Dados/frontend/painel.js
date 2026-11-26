 // CONTROLE DOS LANÇAMENTOS
let tipo = "despesa";
const $ = (id) => document.getElementById(id);

// FORMATAR VALORES EM REAIS
function dinheiro(valor) {
    return valor.toLocaleString("pt-BR", {
        style: "currency",
        currency: "BRL"
    });
}

// FORMATAR DATAS
function dataBR(data) {
    const partes = data.split("-");
    return partes[2] + "/" + partes[1];
}

// OBTER DATA ATUAL
function hoje() {
    const d = new Date();
    d.setMinutes(d.getMinutes() - d.getTimezoneOffset());
    return d.toISOString().slice(0, 10);
}

// CALCULAR PRAZO DAS CONTAS
function prazo(data) {
    const dias = Math.round(
        (new Date(data + "T12:00:00") - new Date(hoje() + "T12:00:00")) / 86400000
    );

    if (dias < 0) return "atrasada";
    if (dias === 0) return "vence hoje";

    return "em " + dias + " dias";
}

// PROTEGER TEXTOS EXIBIDOS NA PÁGINA
function seguro(texto) {
    const div = document.createElement("div");
    div.textContent = texto;
    return div.innerHTML;
}

// CONVERTER VALORES DIGITADOS
function valorDigitado(texto) {
    texto = texto.trim();

    if (texto.includes(",")) {
        texto = texto.replace(/\./g, "").replace(",", ".");
    }

    return texto;
}

// ENVIAR DADOS PARA O PYTHON
async function pedir(url, dados) {
    $("erro").textContent = "";

    const opcoes = dados === undefined ? {} : {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(dados)
    };

    try {
        const resposta = await fetch(url, opcoes);
        const estado = await resposta.json();

        if (!resposta.ok) {
            $("erro").textContent = estado.erro || "Não foi possível concluir a operação.";
            return false;
        }

        mostrar(estado);
        return true;

    } catch (erro) {
        $("erro").textContent = "Não foi possível conectar ao Python. Execute backend/main.py.";
        return false;
    }
}

// ATUALIZAR OS DADOS DA PÁGINA
function mostrar(estado) {

    // MOSTRAR RECEITAS, DESPESAS E SALDO
    $("entradas").textContent = dinheiro(estado.entradas);
    $("saidas").textContent = dinheiro(estado.saidas);
    $("saldo").textContent = dinheiro(estado.saldo);

    $("btn-desfazer").disabled = estado.acoes.length === 0;
    $("btn-pagar").disabled = estado.contas.length === 0;

    // MOSTRAR HISTÓRICO DE LANÇAMENTOS
    $("historico").innerHTML = estado.historico.length
        ? estado.historico.map(t => `
            <div class="no">
                <span class="mono data">${dataBR(t.data)}</span>
                <span class="grande">${seguro(t.descricao)}</span>
                <span class="rotulo etiqueta">${seguro(t.categoria)}</span>
                <span class="mono valor ${t.tipo === "receita" ? "verde" : "vermelho"}">
                    ${t.tipo === "receita" ? "+" : "−"}${dinheiro(t.valor)}
                </span>
            </div>
        `).join("")
        : '<p class="vazio">Nenhum lançamento.</p>';

    // MOSTRAR GASTOS POR CATEGORIA
    const categorias = Object.entries(estado.categorias);

    $("categorias").innerHTML = categorias.length
        ? categorias.map(([nome, valor]) => `
            <div class="linha-ponto">
                <span>${seguro(nome)}</span>
                <span class="pontos"></span>
                <span class="mono">${dinheiro(valor)}</span>
            </div>
        `).join("")
        : '<p class="vazio">Sem despesas.</p>';

    // MOSTRAR PRÓXIMA CONTA A VENCER
    const contas = estado.contas;

    $("urgente").innerHTML = contas.length
        ? `
            <div class="conta-urgente">
                <div>
                    <div class="nome">${seguro(contas[0].descricao)}</div>
                    <div class="mono pequeno">
                        vence ${dataBR(contas[0].vencimento)} · ${prazo(contas[0].vencimento)}
                    </div>
                </div>
                <div class="direita">
                    <span class="carimbo">Próxima</span>
                    <span class="mono numerao">${dinheiro(contas[0].valor)}</span>
                </div>
            </div>
        `
        : '<p class="vazio">Nenhuma conta agendada.</p>';

    // MOSTRAR OUTRAS CONTAS AGENDADAS
    $("outras").innerHTML = contas.slice(1).map(c => `
        <div class="outra-conta">
            <span>${dataBR(c.vencimento)} · ${seguro(c.descricao)}</span>
            <span class="mono">${dinheiro(c.valor)}</span>
        </div>
    `).join("");

    // MOSTRAR AS CINCO MAIORES DESPESAS
    $("maiores").innerHTML = estado.maiores.length
        ? estado.maiores.map(t => `
            <div class="linha-barra">
                <span class="nome">${seguro(t.descricao)}</span>
                <div class="fundo">
                    <div class="barra" style="width: ${100 * t.valor / estado.maiores[0].valor}%"></div>
                </div>
                <span class="mono valor">${dinheiro(t.valor)}</span>
            </div>
        `).join("")
        : '<p class="vazio">Sem despesas.</p>';

    // MOSTRAR AS ÚLTIMAS AÇÕES DA PILHA
    $("pilha").innerHTML = estado.acoes.length
        ? estado.acoes.map((acao, i) => `
            <div class="no ${i === 0 ? "topo-pilha" : ""}">
                <span class="rotulo">${i === 0 ? "Topo" : (i + 1) + "º"}</span>
                <span class="grande">${seguro(acao)}</span>
            </div>
        `).join("")
        : '<p class="vazio">Nada para desfazer.</p>';
}

// ESCOLHER ENTRE RECEITA E DESPESA
function escolherTipo(novo) {
    tipo = novo;

    $("btn-despesa").className = novo === "despesa" ? "btn" : "btn-claro";
    $("btn-receita").className = novo === "receita" ? "btn" : "btn-claro";
}

// BOTÕES DE RECEITA E DESPESA
$("btn-despesa").onclick = () => escolherTipo("despesa");
$("btn-receita").onclick = () => escolherTipo("receita");

// BOTÃO PARA REGISTRAR LANÇAMENTO
$("btn-lancar").onclick = async () => {
    const ok = await pedir("/api/transacao", {
        tipo,
        descricao: $("descricao").value,
        valor: valorDigitado($("valor").value),
        categoria: $("categoria").value,
        data: $("data").value
    });

    if (ok) {
        $("descricao").value = "";
        $("valor").value = "";
        $("categoria").value = "";
    }
};

// BOTÃO PARA AGENDAR CONTA
$("btn-agendar").onclick = async () => {
    const ok = await pedir("/api/conta", {
        descricao: $("conta-descricao").value,
        valor: valorDigitado($("conta-valor").value),
        vencimento: $("conta-vencimento").value
    });

    if (ok) {
        $("conta-descricao").value = "";
        $("conta-valor").value = "";
    }
};

// BOTÃO PARA PAGAR CONTA
$("btn-pagar").onclick = () => pedir("/api/conta/pagar", {});

// BOTÃO PARA DESFAZER ÚLTIMA AÇÃO
$("btn-desfazer").onclick = () => pedir("/api/desfazer", {});

// CARREGAR DATAS E DADOS INICIAIS
$("data").value = hoje();
$("conta-vencimento").value = hoje();

pedir("/api/estado");