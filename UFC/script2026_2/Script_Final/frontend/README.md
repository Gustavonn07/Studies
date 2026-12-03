# PDF & PE Signature Analyzer — Frontend

Frontend responsável pela interface de interação com o sistema de análise de assinaturas digitais em arquivos **PDF** e **PE (Portable Executable)**.

Desenvolvido com React e TypeScript utilizando Vite, permite ao usuário selecionar arquivos, enviá-los para análise e visualizar as informações extraídas pelo backend.

## Tecnologias utilizadas

- **React** — biblioteca para construção da interface.
- **TypeScript** — tipagem estática e segurança durante o desenvolvimento.
- **Vite** — ferramenta de build e servidor de desenvolvimento.

## Estrutura do projeto

```text
frontend/
├── node_modules/
├── public/
├── src/
│   ├── App.tsx
│   ├── main.tsx
│   └── assets/
├── index.html
├── package.json
├── package-lock.json
├── tsconfig.json
└── vite.config.ts
```

| Arquivo / Diretório | Descrição |
|---|---|
| `src/App.tsx` | Componente principal da aplicação, responsável pela seleção de arquivos, comunicação com a API e apresentação dos resultados. |
| `src/main.tsx` | Ponto de entrada da aplicação React. |
| `src/assets/` | Diretório destinado aos recursos estáticos utilizados pela interface. |
| `public/` | Arquivos públicos disponibilizados diretamente pela aplicação. |
| `index.html` | Documento HTML utilizado como base para renderização do React. |
| `package.json` | Configurações do projeto, scripts e dependências. |
| `vite.config.ts` | Configuração do Vite. |
| `tsconfig.json` | Configurações do TypeScript. |

## Instalação e execução

### 1. Criar o projeto

Caso ainda não tenha criado o frontend, execute:

```bash
npm create vite@latest frontend -- --template react-ts
```

### 2. Acessar o diretório

```bash
cd frontend
```

### 3. Instalar as dependências

```bash
npm install
```

### 4. Executar o servidor de desenvolvimento

```bash
npm run dev
```

Por padrão, o Vite disponibiliza a aplicação em:

```text
http://localhost:5173
```

## Funcionalidades

- **Seleção de arquivos:** permite selecionar arquivos PDF e executáveis PE (`.exe`, `.dll` e `.sys`).
- **Envio para análise:** realiza uma requisição HTTP POST para o endpoint `/api/analyze` do backend.
- **Exibição de resultados:** apresenta os dados extraídos das assinaturas digitais.
- **Informações dos certificados:** exibe assinante, emissor, número de série e período de validade.
- **Validação:** apresenta os estados de integridade do documento, validade da assinatura e confiança da cadeia de certificados.
- **Tratamento de erros:** apresenta mensagens quando ocorre alguma falha durante a comunicação ou análise.
- **Estado de carregamento:** informa ao usuário quando um arquivo está sendo analisado.

## Comunicação com o Backend

A comunicação entre frontend e backend é realizada utilizando a API Fetch do JavaScript.

**Endpoint utilizado:**

```text
POST http://localhost:8000/api/analyze
```

O arquivo é enviado através de `FormData`, utilizando o campo `file`, conforme esperado pelo FastAPI.

A resposta recebida é interpretada como JSON e armazenada no estado da aplicação utilizando o hook `useState` do React.

## Fluxo de funcionamento

1. O usuário seleciona um arquivo.
2. A interface prepara o arquivo utilizando `FormData`.
3. O frontend envia uma requisição para o backend.
4. O backend realiza a análise da assinatura digital.
5. A API retorna os resultados em JSON.
6. O frontend apresenta as informações ao usuário.

## Integração

Para executar o sistema completo, é necessário manter os dois servidores ativos:

| Serviço | Endereço |
|---|---|
| Frontend | `http://localhost:5173` |
| Backend | `http://localhost:8000` |
| Documentação da API | `http://localhost:8000/docs` |

O backend precisa estar em execução para que as funcionalidades de análise estejam disponíveis.