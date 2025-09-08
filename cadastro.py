import sqlite3
from datetime import datetime

# Conectar ou criar banco de dados
conn = sqlite3.connect('controle_financeiro.db')
cursor = conn.cursor()

# Criar tabela de transações
cursor.execute('''
CREATE TABLE IF NOT EXISTS transacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tipo TEXT NOT NULL,
    categoria TEXT NOT NULL,
    valor REAL NOT NULL,
    data TEXT NOT NULL,
    descricao TEXT
)
''')
conn.commit()

# Funções
def adicionar_transacao():
    tipo = input("Tipo (Receita/Despesa): ").capitalize()
    categoria = input("Categoria: ")
    valor = float(input("Valor: "))
    data = input("Data (AAAA-MM-DD) [deixe em branco para hoje]: ")
    if not data:
        data = datetime.today().strftime('%Y-%m-%d')
    descricao = input("Descrição (opcional): ")

    cursor.execute('''
    INSERT INTO transacoes (tipo, categoria, valor, data, descricao)
    VALUES (?, ?, ?, ?, ?)
    ''', (tipo, categoria, valor, data, descricao))
    conn.commit()
    print("Transação adicionada!\n")

def ver_resumo():
    print("\nResumo Financeiro:")
    cursor.execute("SELECT SUM(valor) FROM transacoes WHERE tipo='Receita'")
    total_receitas = cursor.fetchone()[0] or 0
    cursor.execute("SELECT SUM(valor) FROM transacoes WHERE tipo='Despesa'")
    total_despesas = cursor.fetchone()[0] or 0
    saldo = total_receitas - total_despesas
    print(f"Total Receitas: R$ {total_receitas:.2f}")
    print(f"Total Despesas: R$ {total_despesas:.2f}")
    print(f"Saldo Final: R$ {saldo:.2f}\n")

def listar_transacoes():
    print("\nTransações cadastradas:")
    cursor.execute("SELECT id, tipo, categoria, valor, data, descricao FROM transacoes ORDER BY data")
    for t in cursor.fetchall():
        print(f"{t[0]} | {t[1]} | {t[2]} | R$ {t[3]:.2f} | {t[4]} | {t[5]}")

# Menu simples
while True:
    print("\n--- Controle Financeiro ---")
    print("1. Adicionar transação")
    print("2. Listar transações")
    print("3. Resumo financeiro")
    print("4. Sair")
    escolha = input("Escolha uma opção: ")

    if escolha == '1':
        adicionar_transacao()
    elif escolha == '2':
        listar_transacoes()
    elif escolha == '3':
        ver_resumo()
    elif escolha == '4':
        break
    else:
        print("Opção inválida. Tente novamente.")

# Fechar conexão
conn.close()
