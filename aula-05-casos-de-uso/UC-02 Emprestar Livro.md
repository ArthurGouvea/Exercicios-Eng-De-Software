UC-02: Emprestar Livro
Ator Principal: Leitor

Atores Secundários: Bibliotecário e Sistema de Pagamento

Pré-condições: * O leitor deve estar cadastrado e logado no sistema.

O catálogo de livros não deve estar vazio.

O leitor não deve possuir multas pendentes (regra de negócio implícita no fluxo de pagamento).

Fluxo Principal:

O Leitor busca o livro desejado no catálogo.

O Sistema verifica a disponibilidade do livro (<> UC-04).

O Leitor confirma a solicitação de empréstimo.

O Sistema registra a data de entrega, marca o livro como "Indisponível" no catálogo e associa o empréstimo ao perfil do leitor.

Fluxo de Exceção:

Livro Indisponível: Se o livro já estiver emprestado, o sistema exibe uma mensagem de aviso e oferece a opção de reserva ou retorno à busca.

Falha no Pagamento: Caso haja pendências financeiras, o Sistema de Pagamento bloqueia a transação e o empréstimo não é concluído.

Pós-condições:

O status do livro é atualizado para "Indisponível" (❌).

Um novo registro é adicionado à lista de empréstimos ativos.

O leitor recebe o acesso ao conteúdo digital do livro.