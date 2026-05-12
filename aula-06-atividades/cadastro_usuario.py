# ============================================================
# 🏛️ SISTEMA DE BIBLIOTECA DIGITAL — Gestão de Usuários
# ============================================================

# Simulação de Banco de Dados (Persistência em memória)
usuarios_cadastrados = ["admin@fiap.com.br", "arthur@dev.com"]

def cadastro_usuario(email: str, senha: str, confirmou_email: bool) -> str:
    """
    Fluxo Realista de Cadastro:
    1. Valida formato (Regex simples)
    2. Verifica duplicidade no 'Banco de Dados'
    3. Simula envio e confirmação
    4. Persiste o dado se tudo estiver correto
    """
    
    # 1. Validação de formato
    if "@" not in email or "." not in email:
        return f"❌ Erro: Formato de e-mail '{email}' é inválido."

    # 2. Verificação de Duplicidade (Verificação de verdade)
    if email in usuarios_cadastrados:
        return f"⚠️ Erro: O e-mail '{email}' já consta na nossa base de dados."

    # 3. Processo de Confirmação
    if not confirmou_email:
        return f"⏳ Erro: Cadastro pendente. O usuário {email} não validou o token de segurança."

    # 4. Persistência (Guardando o e-mail de verdade)
    usuarios_cadastrados.append(email)
    
    # Simulação de log de auditoria (Boa prática de Engenharia)
    print(f"LOG: Novo usuário registrado com sucesso. Total na base: {len(usuarios_cadastrados)}")
    
    return f"✅ Sucesso! O usuário {email} foi registrado e já pode acessar a Biblioteca FIAP."

# ====================================
# TESTES DE FLUXO REAL
# ====================================

# Tentando cadastrar alguém que já existe (Arthur)
print(cadastro_usuario("arthur@dev.com", "123456", True))

# Cadastro novo com sucesso
print(cadastro_usuario("novo_aluno@fiap.com.br", "senha_forte", True))

# Tentando cadastrar o mesmo aluno novamente (Deve barrar agora)
print(cadastro_usuario("novo_aluno@fiap.com.br", "outra_senha", True))

# Verificando a lista final
print(f"\n👥 Lista de usuários no sistema: {usuarios_cadastrados}")