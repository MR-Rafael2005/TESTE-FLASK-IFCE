from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

@app.route('/')
def base():
    return redirect(url_for('index'))

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/usuarios')
def usuarios():
    return render_template('usuarios.html')

@app.route('/produtos')
def produtos():
    return render_template('produtos.html')

app.run(debug=True)