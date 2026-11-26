# Caderneta - Organizador Financeiro

ProjetoEstrutura de Dados.

## Como executar (Windows / VS Code)

1. Abra **Terminal > Novo Terminal**.
2. Execute:

   cd backend
   python main.py

   Se o comando `python` não funcionar no Windows, tente `py main.py`.
4. No navegador, abra **http://localhost:8000**.
5. Para encerrar, pressione **Ctrl+C** no terminal.

**Requisito:** Python 3.8 ou superior. Não é preciso instalar bibliotecas, MySQL, React ou Node.js.

## O que funciona no site?

- Registrar receita e despesa.
- Mostrar saldo, histórico e gastos por categoria.
- Agendar contas e mostrar a mais próxima de vencer.
- Pagar a conta mais próxima de vencer.
- Mostrar as maiores despesas.
- Desfazer o último lançamento, agendamento ou pagamento.
- Rejeitar números inválidos e campos obrigatórios vazios.

**Importante:** os registros ficam em memória. Ao parar o servidor Python, eles são perdidos.