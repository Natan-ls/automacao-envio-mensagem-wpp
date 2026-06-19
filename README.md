# Automação de Mensagens WhatsApp

Este projeto é uma aplicação em Python que realiza a leitura de contatos cadastrados em um banco de dados relacional (Supabase) e realiza o disparo automatizado e personalizado de mensagens de WhatsApp utilizando a Z-API.

## 🗄️ Tabela no Supabase

Para que o projeto funcione, é necessário ter uma tabela criada no Supabase com a seguinte estrutura:

![Diagrama do Schema da Tabela lista_telefone no Supabase](docs/supabase-schema-db.png)


* **Nome da Tabela:** `lista_telefone`

  * `id` (int8, Primary Key)
  * `created_at` (timestamptz)
  * `nome_contato` (varchar)
  * `numero_telefone` (varchar)

**Importante:** Certifique-se de configurar as políticas de RLS (Row Level Security) da tabela para permitir leitura pública caso esteja utilizando a chave `anon` para testes.

## 🔐 Variáveis de Ambiente (.env)

O projeto utiliza variáveis de ambiente para proteger credenciais sensíveis. Crie um arquivo chamado `.env` na raiz do projeto, utilizando o `.env.example` como base:

```env
# Supabase
SUPABASE_URL=sua_url_do_supabase
SUPABASE_KEY=sua_chave_do_supabase

# Z-API
ZAPI_INSTANCE=sua_instancia_aqui
ZAPI_TOKEN=seu_token_da_instancia_aqui
ZAPI_CLIENT_TOKEN=seu_token_de_seguranca_aqui
```

## 🚀 Como Rodar o Projeto

**Pré-requisitos:** Este projeto utiliza o gerenciador de pacotes [uv](https://docs.astral.sh/uv/getting-started/installation/) . Caso não o tenha instalado, acesse a documentação oficial para instalar no seu sistema.

1. **Clone o repositório:**
   **Bash**

   ```
   git clone https://github.com/Natan-ls/automacao-envio-mensagem-wpp.git
   cd automacao-envio-mensagem-wpp
   ```
2. **Crie e ative o ambiente virtual:**
   **Bash**

   ```
   uv venv
   source .venv/bin/activate  # No Linux/Mac
   # ou .venv\Scripts\activate no Windows
   ```
3. **Instale as dependências:**
   **Bash**

   ```
   uv sync
   ```
4. **Execute o script principal:**
   **Bash**

   ```
   python src/main.py
   ```

## 🛠️ Tecnologias Utilizadas

* Python 3
* Supabase (PostgreSQL)
* Z-API
* `requests` e `python-dotenv`
