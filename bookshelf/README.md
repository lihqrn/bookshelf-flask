📚 BookShelf

📌 Descrição
O BookShelf é uma aplicação web simples e intuitiva desenvolvida para amantes da leitura que desejam organizar sua biblioteca pessoal. A aplicação funciona como um catálogo digital onde o usuário pode registrar os livros que já leu ou que pretende ler, mantendo uma lista organizada com títulos e autores. Este projeto resolve o problema de perder o controle das leituras realizadas, centralizando os registros em uma interface limpa e acessível.

🚀 Funcionalidades
Visualização da Estante (Read): Exibe todos os livros cadastrados no sistema em formato de lista, permitindo uma visualização rápida da sua estante virtual.

Cadastro de Livros (Create): Formulário para adicionar novos títulos e autores à base de dados com facilidade.

Remoção de Registros (Delete): Opção de excluir um livro específico da lista com apenas um clique, caso ele tenha sido cadastrado por engano ou não seja mais desejado.

Interface Responsiva: Design em CSS puro planejado para ser agradável e adaptar-se bem às telas.

🛠️ Tecnologias utilizadas
Python 3: Linguagem principal para a lógica do servidor.

Flask: Micro-framework web utilizado para gerenciar as rotas e o backend.

Jinja2: Motor de templates nativo do Flask para injetar dados dinâmicos no HTML.

HTML5 & CSS3: Utilizados para a estruturação e estilização da interface de usuário.

📁 Estrutura do projeto
A organização segue a arquitetura padrão recomendada para projetos Flask:

Plaintext
bookshelf/
│
├── app.py               # Arquivo principal com a lógica, rotas e inicialização do servidor
├── requirements.txt     # Arquivo de texto contendo as bibliotecas dependentes do projeto
├── README.md            # Documentação principal da aplicação
│
├── static/              # Pasta para arquivos estáticos (CSS, JS, Imagens)
│   └── style.css        # Folha de estilos da interface web
│
└── templates/           # Pasta para as páginas HTML renderizadas pelo Flask
    └── index.html       # Página inicial com o formulário e a lista de livros
▶️ Como executar o projeto
Siga os passos abaixo para rodar a aplicação em seu ambiente local:

1. Clone ou baixe este repositório
Abra o terminal e navegue até a pasta onde deseja salvar o projeto.

2. Crie um ambiente virtual (recomendado)
Isso isola as dependências do projeto do resto do seu sistema.

Bash
# No Windows
python -m venv venv

# No Linux/macOS
python3 -m venv venv
3. Ative o ambiente virtual

Bash
# No Windows
venv\Scripts\activate

# No Linux/macOS
source venv/bin/activate
4. Instale as dependências
Com o ambiente ativado, instale o Flask e outras bibliotecas necessárias.

Bash
pip install -r requirements.txt
5. Execute a aplicação

Bash
python app.py
6. Acesse no navegador
Abra o seu navegador web favorito e digite o seguinte endereço:

Plaintext
http://127.0.0.1:5000
⚙️ Requisitos
Python: Versão 3.8 ou superior.

Dependências: (Listadas no requirements.txt)

Flask==3.0.3

Werkzeug==3.0.3

🔮 Melhorias futuras
Persistência em Banco de Dados: Substituir a lista em memória por um banco de dados real, como SQLite ou PostgreSQL, para que os dados não sejam perdidos ao reiniciar o servidor.

Sistema de Autenticação: Criar login e senha para que múltiplos usuários possam ter estantes separadas e privadas.

Filtros e Buscas: Adicionar uma barra de pesquisa para encontrar livros específicos pelo nome do autor ou título.

Avaliação de Livros: Implementar um sistema de notas (de 1 a 5 estrelas) e um campo para comentários ou resenhas sobre a leitura.

👩‍💻 Autora
Lívia Quirino