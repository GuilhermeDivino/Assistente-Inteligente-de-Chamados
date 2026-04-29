# chatbot.py
# Assistente Inteligente de Chamados de TI

import pickle

print("=" * 50)
print("ASSISTENTE INTELIGENTE DE CHAMADOS - TI")
print("=" * 50)

# 1. Carrega os modelos treinados
with open('modelo_chamados.pkl', 'rb') as arquivo:
    modelos = pickle.load(arquivo)

ia_categoria = modelos['categoria']
ia_prioridade = modelos['prioridade']

print("IA carregada. Pronto para atender!")
print("-" * 50)

# 2. Coleta informacoes do usuario
nome = input("Digite seu nome: ")
setor = input("Digite seu setor: ")

print("\nDescreva o problema que voce esta enfrentando.")
print("Exemplos: 'servidor nao responde', 'email nao chega', 'impressora sem papel'")
print("-" * 50)

descricao = input("Problema: ")

# 3. IA faz a triagem
categoria = ia_categoria.predict([descricao])[0]
prioridade = ia_prioridade.predict([descricao])[0]

# 4. Mostra resultado
print("\n" + "=" * 50)
print("RESULTADO DA TRIAGEM")
print("=" * 50)
print("Solicitante:", nome)
print("Setor:", setor)
print("Problema:", descricao)
print("-" * 50)
print("CATEGORIA:", categoria)
print("PRIORIDADE:", prioridade)
print("=" * 50)

# 5. Encaminhamento
print("\n>>> CHAMADO ENCAMINHADO <<<")
print("Equipe de TI notificada!")
print("Categoria:", categoria)
print("Prioridade:", prioridade)
print("Tempo estimado de resposta:")

if prioridade == "Alta":
    print("  - URGENTE: Atendimento em ate 1 hora")
elif prioridade == "Media":
    print("  - Atendimento em ate 4 horas")
else:
    print("  - Atendimento em ate 24 horas")

print("=" * 50)