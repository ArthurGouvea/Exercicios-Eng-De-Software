# ============================================================
# 🏦 SIMULADOR DE TRANSFERÊNCIA — NUBANK (Módulo Engenharia)
# ============================================================

# Célula 1 — BancoDeDados (Participante 4)
class BancoDeDados:
    def __init__(self):
        # BANCO: Dicionário simulando persistência de dados
        self.saldos = {"user_123": 500.0}
        
    def verificar_saldo(self, user_id: str) -> float:
        # Retorna o saldo ou 0.0 caso o usuário não exista
        return self.saldos.get(user_id, 0.0)
    
    def debitar(self, user_id: str, valor: float) -> bool:
        saldo_atual = self.verificar_saldo(user_id)
        
        # Verificação de regra de negócio: saldo suficiente?
        if saldo_atual >= valor:
            self.saldos[user_id] -= valor
            return True
        return False

# Célula 2 — ServidorNubank (Participante 3)
class ServidorNubank:
    def __init__(self):
        # Instancia a camada de dados (Banco)
        self.banco = BancoDeDados()
        
    def processar_transferencia(self, user_id: str, valor: float) -> dict:
        # Implementação do fragmento [alt] do diagrama de sequência
        sucesso = self.banco.debitar(user_id, valor)
        
        if sucesso:
            novo_saldo = self.banco.verificar_saldo(user_id)
            return {"status": "aprovado", "saldo_restante": novo_saldo}
        else:
            return {"status": "recusado", "motivo": "saldo insuficiente"}

# Célula 3 — AppNubank (Participante 2)
class AppNubank:
    def __init__(self):
        # Instancia a camada de comunicação (Servidor)
        self.servidor = ServidorNubank()
        
    def transferir(self, user_id: str, valor: float):
        print(f"[APP] Iniciando transferência de R$ {valor:.2f}...")
        
        # Chamada ao servidor
        resultado = self.servidor.processar_transferencia(user_id, valor)
        
        # Feedback visual ao usuário (Interface)
        if resultado["status"] == "aprovado":
            print(f"✅ Transferência Aprovada! Saldo restante: R$ {resultado['saldo_restante']:.2f}")
        else:
            print(f"❌ Transferência Recusada: {resultado['motivo']}")

# ============================================================
# Célula 4 — Testes (Não altere, apenas execute)
# ============================================================
app = AppNubank()

print("=== Teste 1: Transferência dentro do saldo ===")
app.transferir("user_123", 200.0)   # Esperado: ✅ aprovado (resta 300)

print("\n=== Teste 2: Transferência acima do saldo ===")
app.transferir("user_123", 500.0)   # Esperado: ❌ recusado

print("\n=== Teste 3: Múltiplas transferências ===")
app.transferir("user_123", 100.0)   # Esperado: ✅ aprovado (resta 200)
app.transferir("user_123", 250.0)   # Esperado: ❌ recusado (saldo insuficiente)