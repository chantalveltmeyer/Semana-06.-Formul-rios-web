from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "uma-chave-secreta"

nome_anterior = "c"

@app.route("/", methods=["GET", "POST"])
def index():
    global nome_anterior

    if request.method == "POST":
        novo_nome = request.form.get("name")

        if novo_nome != nome_anterior:
            flash("Looks like you have changed your name!")

        nome_anterior = novo_nome

        return redirect(url_for("index"))

    return render_template("index.html", nome=nome_anterior)