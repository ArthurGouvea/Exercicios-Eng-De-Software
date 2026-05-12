# ============================================================
# 🏛️ SISTEMA DE BIBLIOTECA DIGITAL — Biblioteca FIAP
# ============================================================
catalogo = [
    {"titulo": "Clean Code",            "autor": "Robert C. Martin", "disponivel": True},
    {"titulo": "The Pragmatic Programmer", "autor": "Hunt & Thomas", "disponivel": True},
    {"titulo": "Design Patterns",       "autor": "Gang of Four",     "disponivel": True},
]
emprestimos = []

# ============================================================
# UC-01: LISTAR CATÁLOGO
# ============================================================
print("📚 Catálogo disponível:")
for livro in catalogo:
    status = "✅" if livro["disponivel"] else "❌"
    print(f"  {status} {livro['titulo']} — {livro['autor']}")

# ============================================================
# UC-02: BUSCAR LIVRO
# Ator: Leitor | Pré-condição: catálogo não vazio
# ============================================================
print("\n🔍 Buscando livro...")
busca = "clean" 

for livro in catalogo:
    if busca.lower() in livro["titulo"].lower():
        status = "✅" if livro["disponivel"] else "❌"
        print(f"  [Resultado] {status} {livro['titulo']} ({livro['autor']})")

# ============================================================
# UC-03: EMPRESTAR LIVRO
# <<include>> UC-04 Verificar Disponibilidade
# ============================================================
print("\n📌 Empréstimo:")
leitor = "Ana Silva"
titulo = "Clean Code"

livro_encontrado = next((l for l in catalogo if l["titulo"] == titulo), None)

if livro_encontrado is None:
    print("❌ Livro não encontrado.")
elif not livro_encontrado["disponivel"]:
    print(f"⚠️  '{titulo}' já está emprestado!")
else:
    livro_encontrado["disponivel"] = False
    emprestimos.append({"leitor": leitor, "livro": titulo})
    print(f"✅ '{titulo}' emprestado para {leitor}!")

# ============================================================
# UC-04: DEVOLVER LIVRO
# <<extend>> UC-05 Aplicar Multa
# ============================================================
print("\n🔄 Devolução:")
leitor_devolvendo = "Ana Silva"
titulo_devolvendo = "Clean Code"
sucesso = False

for reg in emprestimos:
    if reg["leitor"] == leitor_devolvendo and reg["livro"] == titulo_devolvendo:
        # Atualiza catálogo
        for livro in catalogo:
            if livro["titulo"] == titulo_devolvendo:
                livro["disponivel"] = True
                break
        emprestimos.remove(reg)
        sucesso = True
        print(f"✅ '{titulo_devolvendo}' devolvido por {leitor_devolvendo}!")
        
        # <<extend>> Aplicar Multa
        atraso = input("Houve atraso? (s/n): ").lower()
        if atraso == 's':
            print("📋 [UC-05] Multa aplicada!")
        break

if not sucesso:
    print("❌ Empréstimo não localizado.")

# ============================================================
# 🔎 ESTADO FINAL
# ============================================================
print("\n📖 Catálogo atualizado:")
for livro in catalogo:
    status = "✅" if livro["disponivel"] else "❌"
    print(f"  {status} {livro['titulo']}")