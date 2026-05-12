# ============================================================
# 🎬 SISTEMA DE STREAMING — Implementação de Diagrama de Classes
# ============================================================

class Filme:
    def __init__(self, titulo: str, duracao: int, genero: str):
        self.__titulo = titulo
        self.__duracao = duracao
        self.__genero = genero

    # Getters e Setters conforme o diagrama
    def getTitulo(self) -> str: return self.__titulo
    def setTitulo(self, titulo: str): self.__titulo = titulo
    
    def getDuracao(self) -> int: return self.__duracao
    def setDuracao(self, duracao: int): self.__duracao = duracao
    
    def getGenero(self) -> str: return self.__genero
    def setGenero(self, genero: str): self.__genero = genero


class Catalogo:
    def __init__(self, titulo: str, qtdFilmes: int):
        self.__titulo = titulo
        self.__qtdFilmes = qtdFilmes
        self.__filmes = []  # Agregação 0..* conforme diagrama

    def adicionarFilme(self, filme: Filme):
        self.__filmes.append(filme)
        self.__qtdFilmes += 1

    def removerFilme(self, filme: Filme):
        if filme in self.__filmes:
            self.__filmes.remove(filme)
            self.__qtdFilmes -= 1

    def listar_filmes(self):
        print(f"\n📂 Catálogo: {self.__titulo} ({self.__qtdFilmes} filmes)")
        for f in self.__filmes:
            print(f"  🎬 {f.getTitulo()} | {f.getDuracao()}min | {f.getGenero()}")


class Avaliacao:
    def __init__(self, nota: float, comentario: str):
        self.__nota = nota
        self.__comentario = comentario
        self.__filme = None # Associação com Filme

    def setFilme(self, filme: Filme): self.__filme = filme
    def getFilme(self) -> Filme: return self.__filme
    def getNota(self) -> float: return self.__nota
    def getComentario(self) -> str: return self.__comentario


class Usuario:
    def __init__(self, nome: str, email: str, plano: str):
        self.__nome = nome
        self.__email = email
        self.__plano = plano
        self.__avaliacoes = [] # Composição 0..* conforme diagrama

    def avaliar(self, filme: Filme, avaliacao: Avaliacao):
        avaliacao.setFilme(filme)
        self.__avaliacoes.append(avaliacao)
        print(f"⭐ {self.__nome} avaliou '{filme.getTitulo()}' com nota {avaliacao.getNota()}")

    def ver_avaliacoes(self):
        print(f"\n📝 Avaliações de {self.__nome}:")
        for av in self.__avaliacoes:
            print(f"  - [{av.getFilme().getTitulo()}]: {av.getNota()} | '{av.getComentario()}'")


class Plataforma:
    def __init__(self, nome: str, pais: str):
        self.__nome = nome
        self.__pais = pais
        self.__catalogos = [] # Composição 1..* conforme diagrama

# ============================================================
# 🚀 EXECUÇÃO (Conforme sua solicitação)
# ============================================================

netflix = Plataforma("Netflix", "EUA")
catalogo = Catalogo("Filmes em Destaque", 0)

filme1 = Filme("Oppenheimer", 180, "Drama")
filme2 = Filme("Barbie", 114, "Comédia")

catalogo.adicionarFilme(filme1)
catalogo.adicionarFilme(filme2)

usuario = Usuario("Ana", "ana@email.com", "Premium")
avaliacao = Avaliacao(9.5, "Incrível! Assisti duas vezes")

usuario.avaliar(filme1, avaliacao)

catalogo.listar_filmes()
usuario.ver_avaliacoes()