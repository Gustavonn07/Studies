# PDF & PE Signature Analyzer — Backend

Backend responsável pela análise de assinaturas digitais em arquivos **PDF** e **PE (Portable Executable)**, desenvolvido com Python e FastAPI.

A aplicação recebe arquivos enviados pelo frontend, identifica seu formato e extrai informações relacionadas às assinaturas digitais, incluindo dados do certificado, algoritmo de hash e estado de validação.

## Tecnologias utilizadas

- **Python** — linguagem de desenvolvimento.
- **FastAPI** — framework para construção da API REST.
- **Uvicorn** — servidor ASGI para execução da aplicação.
- **pyHanko** — leitura e validação de assinaturas digitais em arquivos PDF.
- **Signify** — análise de assinaturas Authenticode em arquivos PE.
- **python-multipart** — suporte ao recebimento de arquivos via `multipart/form-data`.

## Estrutura do projeto

```text
backend/
├── .venv/
├── main.py
└── requirements.txt
```

| Arquivo | Descrição |
|---|---|
| `main.py` | Implementação da API, identificação dos formatos e análise das assinaturas. |
| `requirements.txt` | Dependências necessárias para executar o backend. |
| `.venv/` | Ambiente virtual Python. |

## Instalação e execução

### 1. Acessar o diretório

```bash
cd backend
```

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Executar o servidor

```bash
uvicorn main:app --reload --port 8000
```

A API estará disponível em:

```text
http://localhost:8000
```

A documentação interativa do FastAPI pode ser acessada em:

```text
http://localhost:8000/docs
```

## Endpoint

### POST `/api/analyze`

Recebe um arquivo e realiza a análise de suas assinaturas digitais.

**Parâmetros:**

| Parâmetro | Tipo | Descrição |
|---|---|---|
| `file` | File | Arquivo PDF ou PE enviado via multipart/form-data. |

**Formatos suportados:**
- PDF (`.pdf`)
- PE (`.exe`, `.dll`)

### Exemplo de resposta

```json
{
  "fileName": "document.pdf",
  "format": "pdf",
  "signatureCount": 1,
  "signatures": [
    {
      "fieldName": "Signature1",
      "signer": "Example Signer",
      "issuer": "Example CA",
      "serialNumber": "123456789",
      "certValidFrom": "2025-01-01T00:00:00",
      "certValidUntil": "2027-01-01T00:00:00",
      "signedAt": "2026-01-01T12:00:00",
      "hashAlgorithm": "sha256",
      "intact": true,
      "valid": true,
      "trusted": true,
      "coverage": "ENTIRE_FILE",
      "summary": "Signature is valid"
    }
  ]
}
```

*Os valores apresentados são ilustrativos.*

## Funcionamento

O processo de análise segue as seguintes etapas:

1. **Recebimento:** a API recebe o arquivo enviado pelo cliente.
2. **Identificação:** verifica a assinatura inicial dos bytes do arquivo (`%PDF` ou `MZ`) para identificar seu formato.
3. **Análise:** direciona o arquivo para o analisador correspondente:
   - PDF: utiliza o pyHanko para localizar e validar assinaturas digitais.
   - PE: utiliza o Signify para analisar assinaturas Authenticode.
4. **Extração:** coleta informações dos certificados e das assinaturas encontradas.
5. **Resposta:** retorna os resultados em formato JSON.

## CORS

A aplicação permite requisições originadas de:

```text
http://localhost:5173
```

Essa configuração possibilita a comunicação entre o backend e o frontend durante o desenvolvimento local.

## Observações

- Arquivos que não correspondem aos formatos PDF ou PE são rejeitados.
- Arquivos que não podem ser interpretados retornam HTTP 400.
- Um arquivo pode não possuir nenhuma assinatura digital.
- A validação de integridade, validade e confiança depende dos mecanismos e resultados fornecidos pelas bibliotecas utilizadas.