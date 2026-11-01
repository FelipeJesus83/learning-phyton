# Learning Python 🐍

Repositório dedicado ao estudo prático de fundamentos da linguagem, estruturas de dados, algoritmos e engenharia de software orientada a objetos (**POO**), com integração direta a modelos de Inteligência Artificial de última geração.

---

## 🏆 Projetos em Destaque

### 1. 🤖 TerminalBank AI — Sistema Bancário Autônomo com IA (`terminal_bank_ai.py`)
> **O projeto principal do repositório: Uma arquitetura bancária completa com persistência em disco, Livro-Razão (Ledger) e Consultor Financeiro inteligente integrado ao Google Gemini API.**

> ⚠️ **AVISO IMPORTANTE AOS TESTADORES:**  
> Ao executar e testar o sistema no seu terminal, **NÃO insira dados reais** (como seu CPF verdadeiro ou dados bancários pessoais), pois o sistema possui persistência ativa em banco de dados local (`banco.txt` e `transacoes.txt`). Utilize apenas números e CPFs fictícios de 11 dígitos para testes.

#### Destaques Arquiteturais:
* **Autenticação & Validação Estrita:** Classe `Autenticacao` com verificação de 11 dígitos numéricos, trava etária matemática (`18 <= idd <= 110`), sanitização de entradas e prevenção contra cadastros duplicados.
* **Persistência de Dados & Ledger:** Uso de modo append (`'a'`) em arquivos de texto para registro histórico imutável de todas as movimentações financeiras.
* **Recuperação de Estado Financeiro:** O saldo consolidado não é estático; o construtor `Operacoes.__init__` lê e processa todo o histórico de transações do cliente via parsing de strings (`.split('|')`) para recompor o saldo real a cada nova sessão.
* **Consultor Financeiro com IA (Google Gemini):** Integração com o SDK oficial `google-genai` consumindo o modelo `gemini-3.5-flash-lite`. O sistema envia o histórico real de despesas e depósitos do usuário ao modelo, retornando orientações financeiras contextualizadas e analíticas.
* **Segurança de Credenciais:** Nenhuma chave de API fica hardcoded no código. A autenticação é lida de forma segura diretamente das variáveis de ambiente do sistema operacional (`GEMINI_API_KEY`).

---

### 2. 🏦 Sistema Bancário & Gestão de Contas Clássico (`sistema_bancario.py`)
* **Composição & Agregação:** Relação estrita onde `Pessoa` é composta por `Endereco`, e `Conta` gerencia instâncias de `Pessoa`.
* **Herança Multinível & Polimorfismo:** Especialização de contas com taxas e cheque especial em `ContaCorrente` vs controle de rendimentos em `ContaPoupanca`.

---

### 3. ⚔️ Sertão Roguelike 2.0 (`rpg_poo.py`)
* **Herança & Polimorfismo:** Motor de combate unificado com classes `Guerreiro`, `Mago`, `Arqueiro` e `Monstro` implementando habilidades especiais polimórficas.

---

### 4. 🛒 Simulador de E-commerce (`carrinho.py`)
* **Agregação e Regras de Negócio:** Gerenciamento dinâmico de produtos, subtotal, cupons e remoção segura de itens.

---

### 5. 🔐 Criptografia & Segurança (`criptografia.py` & `forca_senha.py`)
* Algoritmos de embaralhamento de texto e validador de entropia de senhas.

---

## 🛠️ Como Executar o TerminalBank AI

1. **Pré-requisitos:** Python 3.10+ e o SDK do Gemini instalado:
   ```bash
   pip install google-genai
   ```
2. **Configurar sua chave da API Gemini (Variável de Ambiente):**
   - No Windows (PowerShell):
     ```powershell
     [System.Environment]::SetEnvironmentVariable('GEMINI_API_KEY', 'SUA_CHAVE_AQUI', 'User')
     ```
   - No Linux/Mac:
     ```bash
     export GEMINI_API_KEY="SUA_CHAVE_AQUI"
     ```
3. **Clonar e Executar:**
   ```bash
   git clone https://github.com/FelipeJesus83/learning-python.git
   cd learning-python
   python terminal_bank_ai.py
   ```

---

## 👤 Autor

* **Felipe Jesus**  
* GitHub: [@FelipeJesus83](https://github.com/FelipeJesus83)
