from flask import Flask 
app = Flask(__name__)
@app.route("/")
def inicio():
    return """<a href="/suma">suma</a>'
    <br>
    <a href="/resta">resta </a>
    <br>
    <a href="/multiplicacion">multiplicacion </a>
    <br>
    <a href="/divicion">divicion </a>
    """

@app.route("/suma")
def sumar():

    n1 = 5
    n2 = 3
    resultado = n1 + n2
    return f"""
    <h1> suma de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} + {n2} = {resultado}</h1>
    """
@app.route("/resta")
def restar ():

    n1 = 8
    n2 = 3
    resultado = n1 - n2
    return f"""
    <h1> resta de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} - {n2} = {resultado}</h1>
    """

@app.route("/multiplicacion")
def multiplicar ():

    n1 = 8
    n2 = 5
    resultado = n1 * n2
    return f"""
    <h1> multiplicacion de  de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} * {n2} = {resultado}</h1>
    """

@app.route("/divicion")
def dividir ():

    n1 = 10
    n2 = 5
    resultado = n1 / n2
    return f"""
    <h1> divicion de  de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} / {n2} = {resultado}</h1>
    """

