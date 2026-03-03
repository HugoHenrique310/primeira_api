from flask import Flask

app = Flask(__name__)


# pip freeze > requirements.txt
@app.route('/')
def home():
    return '<h1>Hello World!</h1>'


@app.route('/nome')
def saudacao(nome):
    return f'Olá {nome}'


@app.route('/soma/<n1>/<n2>')
def soma(n1, n2):
    try:
        n1 = int(n1)
        n2 = int(n2)
        return f'{n1} + {n2} = {n1 + n2}'
    except ValueError:
        return f'Apenas números'


@app.route('/subtracao/<n1>/<n2>')
def subtracao(n1, n2):
    try:
        n1 = int(n1)
        n2 = int(n2)
        return f'{n1} - {n2} = {n1 - n2}'
    except ValueError:
        return f'Apenas números'


@app.route('/multiplicacao/<n1>/<n2>')
def multiplicacao(n1, n2):
    try:
        n1 = int(n1)
        n2 = int(n2)
        return f'{n1} 8 {n2} = {n1 * n2}'
    except ValueError:
        return f'Apenas números'


@app.route('/divisao/<n1>/<n2>')
def divisao(n1, n2):
    try:
        n1 = int(n1)
        n2 = int(n2)
        return f'{n1 / n2:.2f}'
    except ValueError:
        return f'Apenas números'
    except ZeroDivisionError:
        return f'Apenas números'


@app.route('/verificacao/<n1>/<n2>')
def verificacao(n1, n2):
    try:
        n1 = int(n1)
        if n1 % 2 == 0:
            return f'O numero{n1} é um número par'
        else:
            return f'O numero {n1} é um número impar'
    except ValueError:
        return f'APENAS OS NUMEROS'


if __name__ == '__main__':
    app.run(debug=True, port=5004)