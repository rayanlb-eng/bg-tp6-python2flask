from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Liste en m?moire des personnes (listes et dictionnaires, slides 26, 31 et 32).
persons = [
    {"nom": "DOE", "prenom": "JOHN", "points": 14},
    {"nom": "CARLTON", "prenom": "BOB", "points": 7},
    {"nom": "SMITH", "prenom": "RAYANE", "points": 13},
]


@app.route("/")
def index():
    # Calculs et passage des donn?es au template Jinja (slides 34, 37 et 126?128).
    lignes = len(persons)
    points = sum(person["points"] for person in persons)
    return render_template("index.html", persons=persons, lignes=lignes, points=points)


@app.route("/formAdd")
def form_add():
    # Affichage du formulaire d'ajout avec un template (slides 110?116).
    return render_template("formAdd.html")


@app.route("/addPerson", methods=["POST"])
def add_person():
    # Lecture des champs POST et conversion du nombre (slides 131?134).
    nom = request.form.get("nom", "").strip()
    prenom = request.form.get("prenom", "").strip()
    points_value = request.form.get("points", "").strip()

    try:
        points = int(points_value)
    except ValueError:
        return "Le nombre de points doit ?tre un entier.", 400

    if not nom or not prenom:
        return "Le nom et le pr?nom sont obligatoires.", 400

    # Ajout d'un dictionnaire ? la liste (slides 31, 32 et 40).
    persons.append({"nom": nom, "prenom": prenom, "points": points})
    return redirect(url_for("index"))


@app.route("/formDelete")
def form_delete():
    # Affichage du formulaire de suppression (slides 110?116).
    return render_template("formDelete.html", persons=persons)


@app.route("/deletePerson", methods=["POST"])
def delete_person():
    # Le formulaire transmet l'identifiant de la ligne s?lectionn?e (slide 132).
    selected_ids = request.form.getlist("id")
    try:
        indexes = {int(value) for value in selected_ids}
    except ValueError:
        return "Identifiant de personne invalide.", 400

    # Filtrage des personnes et redirection vers la liste actualis?e (slide 39).
    persons[:] = [person for index, person in enumerate(persons) if index not in indexes]
    return redirect(url_for("index"))


@app.route("/dataJson")
def data_json():
    # S?rialisation JSON assur?e par le template Jinja (slides 33 et 140).
    lignes = len(persons)
    points = sum(person["points"] for person in persons)
    return render_template("dataJson.html", persons=persons, lignes=lignes, points=points)


if __name__ == "__main__":
    # Lancement du serveur Flask local (slides 89?96 et 99).
    app.run(debug=True)
