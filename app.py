from flask import Flask

# intancia do servidor do flask
app = Flask (__name__)

# Rota 1: Página Inicial 
@app.route('/')
def home():
   return  "<h1> Servidor Flask Rodando!</h1>" "<h1>Bem-vindo ao meu servidor Flask!</h1>"

# Rota 2 Sobre aplicação
@app.route('/sobre')
def sobre():
   return "<h1> Sobre a aplicação</h1>" "<p> Esta é uma aplicação Flask.</p>"

# Rota 3 status de aplicação
@app.route('/status')
def status():
    return "<h1>Status da Aplicação</h1>" "<p> Servidor Flask está rodando corretamente.</p>"

if __name__ == '__main__':
   app.run(debug=True)
