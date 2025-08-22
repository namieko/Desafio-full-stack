#importa a classe Flask da biblioteca flask
from flask import Flask

#cria a aplicação
#o __name__ é uma variável especial do Python que diz o nome do arquivo atual 
app = Flask(__name__) 

#Define uma rota para a função
@app.route('/')

#função que será chamada quando alguém abrir o site
def hello():
    return "Hello, World! <3"

#execute esse código só se esse arquivo for rodado diretamente (e não importado de outro lugar)
if __name__ == "__main__":
    #inicia o servidor em modo de depuração (recarrega o sv sozinho)
    app.run(debug=True)
