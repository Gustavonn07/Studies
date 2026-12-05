# Script.py

Script Python para análise de vendas utilizando Pandas.

## Requisitos

- Python 3 instalado.

## Instalação

1. Clone ou baixe este repositório.
2. Abra o terminal na pasta do projeto.
3. (Opcional) Crie um ambiente virtual:

```bash
python -m venv .venv
```

4. Ative o ambiente virtual no Windows:

```powershell
.venv\Scripts\Activate.ps1
```

5. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

Execute o script:

```bash
python script.py
```

O programa irá ler `vendas.csv`, calcular o faturamento geral e por produto e gerar o arquivo `vendas_resultado.xlsx`.

## Arquivos

- `script.py`: código principal.
- `vendas.csv`: arquivo de entrada.
- `requirements.txt`: dependências do projeto.
- `vendas_resultado.xlsx`: planilha gerada.