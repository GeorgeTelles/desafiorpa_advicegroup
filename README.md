# RPA Challenge – Desafio Técnico (Advice Group)

## Visão Geral
- Fiz a automação em Python para o desafio do `https://rpachallenge.com`.
- ele lê a planilha oficial do site e preenche o formulário em 10 rodadas.
- Robusto a mudanças de posição dos campos: identifica inputs pelo texto do rótulo (label), não pela posição na tela.

## Requisitos
- Python `>=3.7` (Windows recomendado).
- Dependências Python listadas em `requirements.txt`.

## Instalação
- Opcional: criar um ambiente virtual.
  - Windows (PowerShell):
    - `python -m venv .venv`
    - `.venv\\Scripts\\Activate.ps1`
- Instalar dependências:
  - `pip install -r requirements.txt`

## Execução
- `python Bot.py`
- O navegador Crome abre, clica em `Start` e executa todas as rodadas.
- Ao final, a janela permanece aberta (configuração `detach`).

## Abordagem Técnica
- Leitura da planilha: baixa de `https://rpachallenge.com/assets/downloadFiles/challenge.xlsx` e carrega com `pandas/openpyxl`.
- Identificação de campos dinamicos: mapeia cada `<label>` para seu `<input>` e preenche conforme o nome de coluna da planilha, ignorando a posição visual.
  - Implementação: ver `\Bot.py:50-60`.
- Sincronização entre rodadas: após `Submit`, espera a troca do DOM usando `staleness_of` de um input da rodada anterior, evitando condições de corrida.
  - Implementação: ver `\Bot.py:73-81`.
- Início do desafio: tentativa resiliente de localizar e clicar no botão `Start` por diferentes seletores.
  - Implementação: ver `\Bot.py:33-48`.

## Estrutura do Projeto
- Arquivos principais:
  - `Bot.py`: automação completa do desafio (não alterado em funcionamento).
  - `requirements.txt`: dependências Python.
  - `.gitignore`: ignora artefatos locais e `challenge.xlsx` baixado.
- Observação: projeto mínimo e direto para execução. Uma estrutura mais ampla (por exemplo, `src/`, `tests/`) pode ser adotada futuramente sem impacto no funcionamento atual.

## Boas Práticas Adotadas
- Seleção por rótulo do campo, evitando dependência de posição.
- `WebDriverWait` com condições explícitas (elemento clicável, presença, staleness) em vez de `sleep` fixo.
- Tempo de espera reduzido e apenas como fallback (`time.sleep(0.3)`), sem bloquear indevidamente.
- Sem credenciais ou segredos; não registra informações sensíveis.

## Troubleshooting
- Chrome/Driver:
  - Se houver erro de driver, atualize o Chrome e reexecute (`webdriver-manager` baixa a versão compatível automaticamente).
  - Verifique conexões/proxy que possam bloquear downloads da planilha ou do driver.
- Tempo de carregamento:
  - Ajuste timeouts em `WebDriverWait` se sua rede estiver lenta.
- Execução headless:
  - O robô foi configurado para abrir a janela do navegador. Headless é possível, mas não é o foco deste desafio.

## O que vocês pediram
- Ler dados de planilha oficial.
- Preencher corretamente os campos em 10 rodadas, mesmo com mudanças de posição.
- Executar de ponta a ponta, com robustez.
