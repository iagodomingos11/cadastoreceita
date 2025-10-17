# 💰 Controle Financeiro em Python

Um simples **sistema de controle financeiro pessoal** desenvolvido em **Python** com uso de **SQLite3** para armazenar receitas e despesas localmente.  
Ideal para quem deseja entender os fundamentos de persistência de dados e manipulação de banco de dados em Python.

---

## 🧩 Funcionalidades

- ✅ Adicionar **transações** (receitas ou despesas)  
- 📋 **Listar** todas as transações registradas  
- 📊 **Resumo financeiro** com total de receitas, despesas e saldo final  
- 🗓️ Registro automático da **data atual** (caso o usuário não informe)  
- 💾 Armazenamento local em **banco de dados SQLite**

---

## ⚙️ Tecnologias Utilizadas

- **Python 3**  
- **SQLite3** (banco de dados leve e embutido)  
- **Datetime** (para manipulação de datas)

---

## 📂 Estrutura do Banco de Dados

O banco de dados é criado automaticamente com o nome `controle_financeiro.db`, contendo a tabela:

| Campo      | Tipo     | Descrição                            |
|-------------|----------|--------------------------------------|
| `id`        | INTEGER  | Identificador único da transação     |
| `tipo`      | TEXT     | Tipo da transação: Receita ou Despesa |
| `categoria` | TEXT     | Categoria (ex: Alimentação, Salário) |
| `valor`     | REAL     | Valor da transação                   |
| `data`      | TEXT     | Data no formato `AAAA-MM-DD`         |
| `descricao` | TEXT     | Observações ou detalhes opcionais    |

---

## 🖥️ Como Executar

### 1️⃣ Requisitos
- Python 3 instalado em sua máquina.

### 2️⃣ Clonar ou baixar o projeto
```bash
git clone https://github.com/seuusuario/controle-financeiro.git
cd controle-financeiro
```

### 3️⃣ Executar o script
```bash
python controle_financeiro.py
```

---

## 🧭 Menu Principal

Ao executar o programa, você verá o seguinte menu no terminal:

```
--- Controle Financeiro ---
1. Adicionar transação
2. Listar transações
3. Resumo financeiro
4. Sair
```

### 🔹 1. Adicionar transação  
Permite cadastrar uma nova **Receita** ou **Despesa**, informando:
- Tipo  
- Categoria  
- Valor  
- Data (ou deixe em branco para usar a data atual)  
- Descrição (opcional)

### 🔹 2. Listar transações  
Exibe todas as transações registradas em ordem de data.

### 🔹 3. Resumo financeiro  
Mostra:
- Total de receitas  
- Total de despesas  
- Saldo final

### 🔹 4. Sair  
Encerra o programa e fecha a conexão com o banco de dados.

---

## 🧠 Exemplo de Uso

```
--- Controle Financeiro ---
1. Adicionar transação
2. Listar transações
3. Resumo financeiro
4. Sair
Escolha uma opção: 1

Tipo (Receita/Despesa): Receita
Categoria: Salário
Valor: 3500
Data (AAAA-MM-DD) [deixe em branco para hoje]:
Descrição (opcional): Pagamento mensal
Transação adicionada!
```

---

## 🧾 Licença
Este projeto é de uso livre para estudos e aprimoramento pessoal.  
Créditos: desenvolvido por [Seu Nome].

---

## 🚀 Sugestões de melhorias

- [ ] Adicionar interface gráfica (Tkinter ou PyQt)  
- [ ] Gerar relatórios em PDF  
- [ ] Filtro por data ou categoria  
- [ ] Exportar dados para CSV ou Excel  
