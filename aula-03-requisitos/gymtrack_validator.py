
# =======================================================
# PARTE 1 — CLASSIFICAÇÃO DE REQUISITOS (GymTrack)
# =======================================================
# RF01: O sistema deve validar o nome do exercício para garantir que não esteja vazio.
# RF02: O sistema deve verificar se o peso inserido está entre 1 e 300 kg.
# RF03: O sistema deve confirmar se o número de repetições é válido (1 a 50).
# 
# RNF01: O sistema deve processar o registro do treino em menos de 200ms.
# RNF02: O sistema deve apresentar uma interface clara com mensagens de status.
# RNF03: O sistema deve garantir que os dados sejam validados antes do salvamento.
# =======================================================


import time

print("🏋️ GymTrack — Validador de Treino")
print("=" * 40)

# --- DADOS DO TREINO (mude os valores para testar!) ---
exercicio = "Elevação lateral"
peso_kg   = 10
repeticoes = 20

# -------------------------------------------------------
# RF01 — O sistema deve validar o nome do exercício
# -------------------------------------------------------
if exercicio != "":
    print(f"✅ [RF01] Exercício válido: {exercicio}")
else:
    print("❌ [RF01] Erro: Nome do exercício não pode ser vazio.")

# -------------------------------------------------------
# RF02 — O peso deve estar entre 1 e 300 kg
# -------------------------------------------------------
if 1 <= peso_kg <= 300:
    print(f"✅ [RF02] Peso válido: {peso_kg}kg")
else:
    print(f"❌ [RF02] Erro: Peso fora do limite (1-300kg).")

# -------------------------------------------------------
# RF03 — As repetições devem estar entre 1 e 50
# -------------------------------------------------------
if 1 <= repeticoes <= 50:
    print(f"✅ [RF03] Repetições válidas: {repeticoes}")
else:
    print(f"❌ [RF03] Erro: Repetições fora do limite (1-50).")

# -------------------------------------------------------
# RNF01 — O registro deve ocorrer em menos de 200ms
# -------------------------------------------------------
inicio = time.time()
# Simula o registro no banco de dados
time.sleep(0.05) 
print(f"✅ Série registrada: {exercicio} | {peso_kg}kg x {repeticoes} reps")

fim = time.time()
tempo_ms = (fim - inicio) * 1000

if tempo_ms < 200:
    print(f"✅ [RNF01] Tempo de registro: {tempo_ms:.0f}ms ← dentro do limite!")
else:
    print(f"❌ [RNF01] Lento demais: {tempo_ms:.0f}ms ← limite é 200ms")

# -------------------------------------------------------
# PARTE 3 — REFLEXÃO
# -------------------------------------------------------
# 1. Qual a diferença entre RF e RNF que você percebeu na prática?
# Resposta: RF foca na função (o "o quê"), RNF foca na qualidade/restrição (o "como").

# 2. O que aconteceria se esquecêssemos o RNF de performance?
# Resposta: O app poderia ficar lento e frustrar o usuário durante o treino.

# 3. Cite 1 RNF que o GymTrack deveria ter mas que você não implementou:
# Resposta: Portabilidade (o app deve rodar tanto em Android quanto em iOS).