"""
run.py — Ponto de entrada do sistema BPO Financeiro
====================================================
Execute este arquivo para iniciar o servidor:

    python run.py

O sistema estará disponível em: http://localhost:5000
Login padrão: admin@bpo.com / admin123
"""

import os
import sys

# Garante que o diretório raiz do projeto está no path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.db import init_db, seed_demo_data

DB_PATH = os.path.join(os.path.dirname(__file__), 'database', 'bpo_financeiro.db')

if __name__ == '__main__':
    # Inicializa o banco na primeira execução
    if not os.path.exists(DB_PATH):
        print("📦 Primeiro acesso — criando banco de dados...")
        init_db()
        seed_demo_data()

    from backend.app import app
    print("\n" + "="*50)
    print("  🚀 BPO Financeiro — Servidor iniciado")
    print("="*50)
    print("  URL:   http://localhost:5000")
    print("  Login: admin@bpo.com")
    print("  Senha: admin123")
    print("="*50 + "\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
