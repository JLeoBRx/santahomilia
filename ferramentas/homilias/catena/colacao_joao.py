"""Catena Aurea, João, Etapa 1: o mesmo que colacao_marcos.py, com os dados de João (livros.py).

Uso: python3 colacao_joao.py COMANDO ... (os comandos de colacao_marcos.py)
"""
import os
import runpy
import sys

os.environ['CATENA_LIVRO'] = 'joao'
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
runpy.run_path(os.path.join(AQUI, 'colacao_marcos.py'), run_name='__main__')
