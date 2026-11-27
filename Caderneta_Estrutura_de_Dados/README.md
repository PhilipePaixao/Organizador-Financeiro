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

RELATÓRIO – PROJETO DE ESTRUTURA DE DADOS
Projeto: Caderneta – Organizador Financeiro  
Disciplina: Estrutura de Dados  
Integrantes: Philipe e Marian

1. Descrição do projeto
O Caderneta é um sistema de organização financeira desenvolvido para cadastrar receitas, despesas e contas a pagar. Ele permite consultar o saldo, acompanhar gastos por categoria, visualizar lançamentos e desfazer operações realizadas.

2. Justificativa do tema
O projeto foi escolhido para facilitar o controle financeiro pessoal, reunindo informações que normalmente ficam espalhadas em anotações ou aplicativos diferentes.

3. Estruturas de dados utilizadas
Dicionário: utilizado para armazenar os lançamentos financeiros e as contas agendadas. Cada registro possui um identificador, facilitando sua localização e organização. Também permite agrupar despesas por categoria.

Pilha: utilizada para armazenar as ações realizadas e permitir desfazer a última operação. Segue o princípio LIFO, no qual a última ação registrada é a primeira a ser removida.

Essas estruturas foram escolhidas por atenderem diretamente às necessidades de armazenamento e controle das operações.

4. Desenvolvimento e funcionamento
O sistema utiliza Python para processar os dados e HTML, CSS e JavaScript para a interface. O usuário realiza as operações pelo navegador, enquanto o servidor Python recebe as informações, executa as funções e atualiza os resultados.

5. Desafios e soluções
Os principais desafios foram validar corretamente os valores informados e implementar a função de desfazer pagamentos. As soluções envolveram verificações dos dados e o uso da pilha para recuperar operações anteriores e restaurar contas agendadas.

6. Resultados obtidos
O sistema permite registrar movimentações financeiras, calcular o saldo, organizar despesas, agendar contas e desfazer ações.

Os dados são mantidos em memória durante a execução, sendo perdidos quando o servidor é encerrado.

7. Instruções de execução
1. Abrir a pasta do projeto no VS Code.
2. Acessar a pasta `backend` pelo terminal.
3. Executar o comando `python main.py`.
4. Acessar `http://localhost:8000` pelo navegador.

8. Participação dos integrantes
Philipe: Ficou responsável pelo dicionário, slide e o relatório.
Marian: Ficou responsável pela pilha, front-end e o funcionamento do HTTP.  

9. Conclusão
O desenvolvimento do Caderneta permitiu aplicar os conceitos de dicionário e pilha em uma situação prática. O projeto demonstrou como essas estruturas podem ser utilizadas para organizar dados, realizar cálculos financeiros e controlar ações do usuário.
