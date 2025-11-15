from flask import Flask, render_template, request
from datetime import datetime
app = Flask(__name__) 
"""@app.get("/") 
def home(): 
# On passera des données à la page à l'étape suivante
    return render_template("hello.html")"""

@app.get("/")
def home():
    prenom = request.args.get("prenom", "Alex")
    cours = ["Flask", "Jinja", "HTTP"]
    aujourdhui = datetime.now()
    return render_template("hello.html",
                           prenom=prenom,
                           cours=cours,
                           aujourdhui=aujourdhui)


@app.get("/bonjour/<nom>") 
def bonjour(nom): 
    aujourdhui = datetime.now()
    return render_template("hello.html", 
                           prenom=nom, 
                           cours=["Flask"], 
                           aujourdhui=aujourdhui)

@app.get("/a-propos")
def aPropos():
    return render_template("a-propos.html") 
if __name__ == "__main__": 
    app.run(debug=True)