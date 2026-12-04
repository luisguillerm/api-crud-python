from flask import Flask, request, jsonify

app = Flask(__name__)

# Lista que funciona como base de datos en memoria
alumnos = [{"id": 1, "nombre": "Ana", "carrera": "Redes"}]


# BUSCAR todos
@app.route("/alumnos", methods=["GET"])
def listar():
    return jsonify(alumnos), 200


# BUSCAR uno por id
@app.route("/alumnos/<int:id>", methods=["GET"])
def buscar(id):
    for a in alumnos:
        if a["id"] == id:
            return jsonify(a), 200
    return jsonify({"error": "Alumno no encontrado"}), 404


# AGREGAR
@app.route("/alumnos", methods=["POST"])
def agregar():
    datos = request.get_json(silent=True)
    if not datos or "nombre" not in datos:
        return jsonify({"error": "Falta el nombre"}), 400
    nuevo_id = max([a["id"] for a in alumnos], default=0) + 1
    nuevo = {"id": nuevo_id, "nombre": datos["nombre"], "carrera": datos.get("carrera", "")}
    alumnos.append(nuevo)
    return jsonify(nuevo), 201


# ACTUALIZAR
@app.route("/alumnos/<int:id>", methods=["PUT"])
def actualizar(id):
    datos = request.get_json(silent=True)
    if not datos:
        return jsonify({"error": "No se enviaron datos"}), 400
    for a in alumnos:
        if a["id"] == id:
            a["nombre"] = datos.get("nombre", a["nombre"])
            a["carrera"] = datos.get("carrera", a["carrera"])
            return jsonify(a), 200
    return jsonify({"error": "Alumno no encontrado"}), 404


# ELIMINAR
@app.route("/alumnos/<int:id>", methods=["DELETE"])
def eliminar(id):
    for a in alumnos:
        if a["id"] == id:
            alumnos.remove(a)
            return jsonify({"mensaje": "Alumno eliminado"}), 200
    return jsonify({"error": "Alumno no encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)
