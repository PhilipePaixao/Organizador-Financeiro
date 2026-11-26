import json
import math
import mimetypes
import re
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from estruturas import agendar, desfazer, estado, pagar, registrar

# LOCALIZAR A PASTA DO SITE
PASTA_SITE = Path(__file__).resolve().parent.parent / "frontend"

# VALIDAR VALORES
def validar_valor(texto):
    # Aceita diferentes formatos de valores
    texto = str(texto).strip()

    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")

    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", texto):
        texto = texto.replace(".", "")

    valor = round(float(texto), 2)

    if not math.isfinite(valor) or valor <= 0:
        raise ValueError("Valor inválido")

    return valor

# VALIDAR DATAS
def validar_data(texto):
    return date.fromisoformat(texto).isoformat()

# SERVIDOR DO SISTEMA
class Servidor(BaseHTTPRequestHandler):
    # ENVIAR DADOS EM JSON

    def responder_json(self, dados, codigo=200):
        corpo = json.dumps(dados, ensure_ascii=False).encode("utf-8")

        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    # CARREGAR O SITE E CONSULTAR DADOS
    def do_GET(self):

        # Retorna os dados atualizados
        if self.path == "/api/estado":
            self.responder_json(estado())
            return

        # Localiza os arquivos do frontend
        nome = "index.html" if self.path == "/" else self.path.lstrip("/")
        arquivo = (PASTA_SITE / nome).resolve()

        # Verifica se o arquivo existe
        if PASTA_SITE not in arquivo.parents or not arquivo.is_file():
            self.send_error(404)
            return

        # Envia o arquivo para o navegador
        conteudo = arquivo.read_bytes()

        self.send_response(200)
        self.send_header(
            "Content-Type",
            mimetypes.guess_type(arquivo.name)[0] or "text/plain"
        )
        self.send_header("Content-Length", str(len(conteudo)))
        self.end_headers()
        self.wfile.write(conteudo)

    # RECEBER AÇÕES DO USUÁRIO
    def do_POST(self):
        try:
            # Recebe os dados enviados pelo site
            tamanho = int(self.headers.get("Content-Length", "0"))

            if tamanho <= 0 or tamanho > 10000:
                raise ValueError("Tamanho inválido")

            dados = json.loads(self.rfile.read(tamanho))

            # REGISTRAR RECEITA OU DESPESA
            if self.path == "/api/transacao":
                tipo = dados["tipo"]

                if tipo not in ("receita", "despesa"):
                    raise ValueError("Tipo inválido")

                descricao = dados["descricao"].strip()
                valor = validar_valor(dados["valor"])
                data = validar_data(dados["data"])

                if not descricao:
                    raise ValueError("Descrição vazia")

                categoria = dados.get("categoria", "").strip() or "Outros"

                registrar(tipo, descricao, valor, categoria, data)

            # AGENDAR CONTA
            elif self.path == "/api/conta":
                descricao = dados["descricao"].strip()
                valor = validar_valor(dados["valor"])
                vencimento = validar_data(dados["vencimento"])

                if not descricao:
                    raise ValueError("Descrição vazia")

                agendar(descricao, valor, vencimento)


            # PAGAR CONTA
            elif self.path == "/api/conta/pagar":
                pagar()

            # DESFAZER ÚLTIMA AÇÃO
            elif self.path == "/api/desfazer":
                desfazer()

            # VERIFICAR ENDEREÇO INVÁLIDO
            else:
                self.send_error(404)
                return

        # TRATAR ERROS DE PREENCHIMENTO
        except (ValueError, KeyError, TypeError, AttributeError, OverflowError):
            self.responder_json({
                "erro": "Preencha descrição, valor e data corretamente."
            }, 400)
            return

        # Atualiza os dados após cada ação
        self.responder_json(estado())

# INICIAR O SISTEMA
if __name__ == "__main__":
    print("Caderneta disponível em http://localhost:8000")
    print("Para encerrar, pressione Ctrl+C.")

    HTTPServer(("127.0.0.1", 8000), Servidor).serve_forever()