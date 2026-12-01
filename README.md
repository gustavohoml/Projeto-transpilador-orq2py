
# OrqLang — Transpilador para Python

**INF1022 — Analisadores Léxicos e Sintáticos | PUC-Rio**

**Professor:** Vitor Pinheiro de Almeida  
**Modalidade:** dupla

## Integrantes

| Nome | Matrícula | GitHub |
| --- | --- | --- |
| Gustavo Martins | 2320437 | [gustavohoml](https://github.com/gustavohoml) |
| David Pinheiro | XXXXXXX | [DavidPin-Git](https://github.com/DavidPin-Git) |

## Sobre o projeto

Este projeto foi desenvolvido como trabalho final da disciplina INF1022 e consiste em um **transpilador da linguagem OrqLang para Python**.

OrqLang é uma linguagem de domínio específico (DSL) voltada à orquestração de tarefas e serviços. O transpilador recebe um arquivo `.orq`, realiza a análise léxica e sintática, constrói uma árvore sintática abstrata (AST) e gera um arquivo `.py` executável.

O código Python gerado utiliza as funções de serviço e o runtime auxiliar fornecidos pelo professor.

```text
Arquivo .orq
     |
     v
Analisador léxico (Lexer)
     |
     v
Analisador sintático (Parser)
     |
     v
Árvore sintática abstrata (AST)
     |
     v
Gerador de código Python
     |
     v
Arquivo .py
     |
     v
Runtime de serviços
```

## Tecnologias utilizadas

- Python 3.10 ou superior;
- PLY (Python Lex-Yacc);
- Git e GitHub para versionamento;
- GitHub Codespaces como ambiente de desenvolvimento;
- Live Share para desenvolvimento colaborativo;
- Trello para organização e acompanhamento das tarefas.

## Estrutura do projeto

```text
.
├── enunciado/
│   └── INF1022_Trabalho_Final_OrqLang_2026_2.pdf
├── exemplos/
├── gerado/
├── orqlang-kit/
│   ├── docs/
│   └── enunciado.md
├── runtime/
│   ├── __init__.py
│   ├── servicos.py
│   └── orqlang_runtime.py
├── testes/
│   ├── invalidos/
│   ├── programas/
│   ├── test_servicos.py
│   └── testes_invalidos.py
├── transpilador/
│   ├── __init__.py
│   ├── lexer.py
│   ├── parser.py
│   ├── ast_nodes.py
│   ├── generator.py
│   └── main.py
├── .gitignore
├── README.md
└── requirements.txt
```

### Principais arquivos

| Arquivo | Responsabilidade |
| --- | --- |
| `lexer.py` | Reconhecimento dos tokens e tratamento de erros léxicos. |
| `parser.py` | Análise sintática, construção da AST e tratamento de erros. |
| `ast_nodes.py` | Definição dos nós da árvore sintática abstrata. |
| `generator.py` | Tradução da AST para código Python. |
| `main.py` | Interface de linha de comando e gerenciamento dos arquivos de entrada e saída. |
| `servicos.py` | Biblioteca de serviços fornecida pelo professor. |
| `orqlang_runtime.py` | Runtime auxiliar para execução paralela. |

## Instalação

### Pré-requisitos

- Python 3.10 ou superior;
- Gerenciador de pacotes pip;
- Git, caso o projeto seja obtido por clonagem do repositório.

O projeto também pode ser executado diretamente no GitHub Codespaces.

### 1. Obter o projeto

Clone o repositório:

```bash
git clone <URL_DO_REPOSITORIO>
cd Projeto-transpilador-orq2py
```

Caso esteja utilizando o arquivo ZIP, basta extraí-lo e abrir um terminal na raiz da pasta extraída.

### 2. Instalar as dependências

Na raiz do projeto, execute:

```bash
python -m pip install -r requirements.txt
```

O arquivo `requirements.txt` contém a dependência PLY, utilizada na implementação do lexer e do parser.

### 3. Verificar a instalação

```bash
python --version
python -c "import ply; print('PLY instalado com sucesso!')"
```

## Execução

Todos os comandos abaixo devem ser executados na raiz do projeto.

### 1. Transpilar um programa OrqLang

A interface de linha de comando recebe dois argumentos: o arquivo OrqLang de entrada e o arquivo Python de saída.

```bash
python -m transpilador.main <entrada.orq> <saida.py>
```

Por exemplo:

```bash
python -m transpilador.main exemplos/01_basico.orq gerado/01_basico.py
```

Em caso de sucesso, será exibida a mensagem:

```text
Arquivo gerado: gerado/01_basico.py
```

### 2. Executar o código Python gerado

No Linux, macOS ou GitHub Codespaces:

```bash
PYTHONPATH=. python gerado/01_basico.py
```

No Windows PowerShell:

```powershell
$env:PYTHONPATH="."
python gerado/01_basico.py
```

No Prompt de Comando do Windows (CMD):

```cmd
set PYTHONPATH=.
python gerado/01_basico.py
```

A configuração do `PYTHONPATH` permite que o Python encontre o pacote `runtime` durante a execução dos arquivos gerados.

A saída esperada para o exemplo básico é:

```text
Ana
```

### 3. Executar um exemplo com paralelismo

```bash
python -m transpilador.main exemplos/06_paralelo_bonus.orq gerado/06_paralelo_bonus.py
PYTHONPATH=. python gerado/06_paralelo_bonus.py
```

Saída esperada:

```text
300
```

## Funcionalidades implementadas

### Análise léxica

- Reconhecimento de palavras reservadas;
- Identificadores;
- Números inteiros e decimais;
- Strings entre aspas duplas;
- Booleanos `VERDADEIRO` e `FALSO`;
- Operadores aritméticos e de comparação;
- Comentários iniciados por `#`;
- Identificação de caracteres ilegais e controle de linhas.

### Análise sintática e geração de código

- Estrutura de programa delimitada por `INICIO` e `FIM`;
- Atribuição e reatribuição de variáveis com `VAR`;
- Impressão de valores e expressões com `IMPRIMIR`;
- Chamadas de serviços com ou sem argumentos e retorno;
- Expressões aritméticas e relacionais;
- Precedência e associatividade dos operadores;
- Menos unário e expressões entre parênteses;
- Condicionais `SE`, `ENTAO` e `SENAO`;
- Repetições `REPITA` e `VEZES`;
- Aninhamento de estruturas de controle;
- Geração de código Python com indentação;
- Tratamento de erros léxicos, sintáticos e de destinos duplicados em blocos paralelos.

### Bônus — Paralelismo

O projeto implementa a extensão opcional `PARALELO`, prevista no enunciado como bônus de até 10 pontos percentuais.

Os blocos paralelos possuem as seguintes características:

- Pelo menos duas chamadas de serviço;
- Todas as chamadas possuem variável de saída;
- As variáveis de saída de um mesmo bloco devem ser distintas;
- Apenas comandos `SERVICO` são permitidos diretamente dentro do bloco;
- Os argumentos são avaliados antes do início da execução paralela;
- A execução do programa continua após a conclusão de todas as chamadas.

A concorrência utiliza a função `executar_paralelo()`, disponibilizada no arquivo `runtime/orqlang_runtime.py`.

## Precedência dos operadores

Da menor para a maior precedência:

| Ordem | Operadores | Associatividade |
| --- | --- | --- |
| 1 | `==`, `!=`, `<`, `<=`, `>`, `>=` | Não associativos |
| 2 | `+`, `-` | Esquerda |
| 3 | `*`, `/` | Esquerda |
| 4 | `-` unário | Direita |
| 5 | Valores, identificadores e parênteses | — |

Comparações encadeadas, como `1 < x < 10`, não são permitidas.

## Exemplo de tradução

### Código OrqLang

```text
INICIO
    VAR x = 10

    SE x > 5 ENTAO
        IMPRIMIR "Maior que 5"
    SENAO
        IMPRIMIR "Menor ou igual a 5"
    FIM

    REPITA 3 VEZES
        IMPRIMIR x
    FIM
FIM
```

### Código Python gerado

```python
from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

x = 10

if (x > 5):
    print('Maior que 5')
else:
    print('Menor ou igual a 5')

for _ in range(3):
    print(x)
```

### Saída

```text
Maior que 5
10
10
10
```

## Testes e validação

O projeto possui testes individuais dos componentes e programas completos para validar o funcionamento do transpilador.

### Testar o lexer

```bash
python -m transpilador.lexer
```

São apresentados os tokens reconhecidos, seus valores e as respectivas linhas, além de um caso de erro léxico.

### Testar o parser

```bash
python -m transpilador.parser
```

Resultado obtido:

```text
RESULTADO FINAL: 62/62 testes aprovados
```

Os testes incluem comandos básicos, expressões, precedência, associatividade, condicionais, repetições, paralelismo e programas inválidos.

### Testar o gerador

```bash
python -m transpilador.generator
```

Esse comando realiza a tradução de um programa de exemplo e executa o Python produzido.

### Testar a rejeição de programas inválidos

```bash
python testes/testes_invalidos.py
```

Resultado obtido:

```text
RESULTADO: 7/7
```

Os testes verificam se o transpilador retorna um código de erro, apresenta uma mensagem de diagnóstico e não cria um arquivo Python para uma entrada inválida.

### Testar a biblioteca de serviços

```bash
python -m unittest discover -s testes -p "test_*.py"
```

Resultado obtido:

```text
Ran 4 tests
OK
```

### Testar programas completos

A pasta `testes/programas/` contém 19 programas OrqLang, incluindo 17 válidos e dois inválidos, acompanhados dos respectivos arquivos `.esperado.txt`.

Exemplo de execução:

```bash
python -m transpilador.main testes/programas/01_expressoes.orq gerado/01_expressoes.py

PYTHONPATH=. python gerado/01_expressoes.py
```

No Linux ou Codespaces, a saída pode ser comparada automaticamente com o resultado esperado:

```bash
PYTHONPATH=. python gerado/01_expressoes.py | diff - testes/programas/01_expressoes.esperado.txt
```

Caso não existam diferenças, o comando `diff` não apresentará nenhuma mensagem.

### Resumo dos resultados

| Categoria | Resultado |
| --- | --- |
| Testes do parser | 62/62 aprovados |
| Rejeição de programas inválidos | 7/7 aprovados |
| Biblioteca de serviços | 4/4 aprovados |
| Programas completos | 19/19 resultados correspondentes |

## Tratamento de erros

Quando um erro léxico, sintático ou de destinos duplicados em um bloco paralelo é identificado, a análise é interrompida e o transpilador não gera um novo arquivo Python.

Exemplo de entrada inválida:

```text
INICIO
VAR x = 10
IMPRIMIR x
```

Mensagem esperada:

```text
ERRO: Fim inesperado do programa.
```

Sempre que possível, as mensagens indicam o token ou caractere associado ao erro e sua respectiva linha.

## Limitações

- Os operadores lógicos opcionais `E`, `OU` e `NAO` não foram implementados.
- Não há tabela de símbolos ou verificação estática de tipos.
- Não é realizada validação prévia da existência dos serviços ou da quantidade e dos tipos de seus argumentos.
- Não há recuperação de erros: a análise é interrompida ao identificar o primeiro erro.
- Strings não possuem tratamento específico para aspas escapadas.
- A tradução de repetições utiliza `range()`, sem validação explícita de contagens negativas.
- Identificadores são traduzidos diretamente para Python, sem tratamento de colisões com nomes reservados ou auxiliares.
- Dependências entre resultados de chamadas de um mesmo bloco paralelo não são verificadas estaticamente.

## Organização do desenvolvimento

O desenvolvimento foi realizado em dupla, utilizando Git e GitHub para versionamento e integração das alterações.

O GitHub Codespaces foi utilizado como ambiente de programação, juntamente com o Live Share para colaboração simultânea. As atividades foram organizadas no Trello, com tarefas numeradas, pré-requisitos e acompanhamento do progresso.

## Documentação

- Enunciado do trabalho: `enunciado/`
- Documentação dos serviços: `orqlang-kit/docs/servicos.md`
- Programas de exemplo: `exemplos/`
- Programas de teste e resultados esperados: `testes/`

---

Projeto desenvolvido para a disciplina INF1022 — Analisadores Léxicos e Sintáticos, PUC-Rio.
