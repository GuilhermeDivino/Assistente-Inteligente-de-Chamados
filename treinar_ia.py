# treinar_ia.py
# Treina a IA para classificar chamados de TI
# VERSAO SIMPLIFICADA - sem pandas

import csv
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import pickle

print("=== TREINANDO ASSISTENTE DE CHAMADOS ===")

# 1. Carrega dados do CSV manualmente
descricoes = []
categorias = []
prioridades = []

with open('dados_chamados.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        descricoes.append(linha['descricao'])
        categorias.append(linha['categoria'])
        prioridades.append(linha['prioridade'])

print("Dados carregados:", len(descricoes), "exemplos")

# 2. Cria IA para CATEGORIA
ia_categoria = Pipeline([
    ('contador', CountVectorizer()),
    ('classificador', MultinomialNB())
])

ia_categoria.fit(descricoes, categorias)
print("IA de CATEGORIA treinada!")

# 3. Cria IA para PRIORIDADE
ia_prioridade = Pipeline([
    ('contador', CountVectorizer()),
    ('classificador', MultinomialNB())
])

ia_prioridade.fit(descricoes, prioridades)
print("IA de PRIORIDADE treinada!")

# 4. Salva modelos
modelos = {
    'categoria': ia_categoria,
    'prioridade': ia_prioridade
}

with open('modelo_chamados.pkl', 'wb') as arquivo:
    pickle.dump(modelos, arquivo)

print("Modelos salvos com sucesso!")
print("Arquivo criado: modelo_chamados.pkl")