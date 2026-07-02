# Cenario: B - Cinema
# Aluno: Guilherme Marcussi Freitas

from datetime import datetime

from flask import Blueprint, redirect, render_template, request, url_for

from models import Filme, Sala, Sessao, db

cinema_bp = Blueprint("cinema", __name__, url_prefix="/cinema")


@cinema_bp.route("/")
def index():
    return render_template("cinema/lista_sessoes.html", sessoes=Sessao.listar_com_detalhes())


@cinema_bp.route("/sessao/cadastrar", methods=["GET", "POST"])
def cadastrar_sessao():
    filmes = Filme.listar()
    salas = Sala.listar()
    if request.method == "POST":
        try:
            nova = Sessao(filme_id=int(request.form.get("filme_id")), sala_id=int(request.form.get("sala_id")), data_hora=datetime.strptime(request.form.get("data_hora"), "%Y-%m-%dT%H:%M"), preco=float(str(request.form.get("preco")).replace(",", ".")))
            db.session.add(nova)
            db.session.commit()
            return redirect(url_for("cinema.index"))
        except (TypeError, ValueError):
            return render_template("cinema/formulario_sessao.html", filmes=filmes, salas=salas, erro="Preencha todos os campos corretamente.")
    return render_template("cinema/formulario_sessao.html", filmes=filmes, salas=salas)
