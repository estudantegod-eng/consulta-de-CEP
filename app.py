from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

def consultar_cep(cep):
    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        resposta = requests.get(url)

        if resposta.status_code == 200:
            dados = resposta.json()

            if "erro" in dados:
                return None

            return dados
    except:
        return None


@app.route("/", methods=["GET", "POST"])
def index():
    endereco = None
    erro = None

    if request.method == "POST":
        cep = request.form.get("cep")

        if cep:
            dados = consultar_cep(cep)

            if dados:
                endereco = dados
            else:
                erro = "CEP não encontrado."

    return render_template("index.html", endereco=endereco, erro=erro)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
