from flask import Flask, request, jsonify

app = Flask(__name__)

alumnos = {
    "juan": 7,
    "ana": 9,
    "carlos": 6
}

# Obtener nota individual
@app.route("/nota/<nombre>", methods=["GET"])
def obtener_nota(nombre):
    nombre = nombre.lower()
    if nombre in alumnos:
        return jsonify({
            "alumno": nombre,
            "nota": alumnos[nombre]
        })
    else:
        return jsonify({"error": "Alumno no encontrado"}), 404


# Asignar o actualizar nota
@app.route("/nota", methods=["POST"])
def asignar_nota():
    data = request.json
    nombre = data.get("nombre").lower()
    nota = data.get("nota")

    alumnos[nombre] = nota

    return jsonify({
        "mensaje": "Nota asignada correctamente",
        "alumno": nombre,
        "nota": nota
    })


# NUEVO ENDPOINT
@app.route("/alumnos", methods=["GET"])
def obtener_todos():
    return jsonify(alumnos)


if __name__ == "__main__":
    app.run(debug=True)
