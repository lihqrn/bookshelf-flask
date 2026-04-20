from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

livros = [
    {"id": 1, "titulo": "1984", "autor": "George Orwell"},
    {"id": 2, "titulo": "O Senhor dos Anéis", "autor": "J.R.R. Tolkien"}
]
proximo_id = 3

@app.route('/')
def index():
    return render_template('index.html', livros=livros)

@app.route('/adicionar', methods=['POST'])
def adicionar():
    global proximo_id
    
    titulo = request.form.get('titulo')
    autor = request.form.get('autor')
    
    if titulo and autor:
        novo_livro = {"id": proximo_id, "titulo": titulo, "autor": autor}
        livros.append(novo_livro)
        proximo_id += 1
        
    return redirect(url_for('index'))

@app.route('/deletar/<int:livro_id>')
def deletar(livro_id):
    global livros
    livros = [livro for livro in livros if livro['id'] != livro_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)