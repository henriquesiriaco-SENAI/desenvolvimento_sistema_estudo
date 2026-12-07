#1 - INSTALAR UM PROGRAMA."PIP"
# pip install flask
# 2 - Abrir o terminal e instlar o pip install flask

from flask import Flask, render_template

#CRIAR UMA VARIÁVEL "APP" COM AS FUNCIONALIDADES
#DO FLASK.
app = Flask(__name__)

#FUNÇÃO PARA CHAMAR O ARQUIVO PRINCIPAL 'index.html'.

@app.route('/')
def home():
    return render_template('index.html')

#o ENDERECO DO SITE MUDOU PARA 127.0.0.1:5000/SOBRE
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')
@app.route('/servicos')
def servicos():
    return render_template('servicos.html')

#FUNÇÃO PARA EXECUTAR O ARQUIVO PYTHON (APP.PY).p
if __name__ == "__main__":
    app.run(debug=True)