from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/estudiantes/api/v1/hola', methods=['GET'])
def hola():
    return jsonify({"mensaje": "Bienvenido a la API de estudiantes"})

@app.route('/estudiantes/api/v1/saludo', methods=['GET'])
def saludo():
    nombre = request.args.get('nombre')
    if not nombre:
        return jsonify({"error": "Debe de ingresar el nombre del estudiante"}), 400
    return jsonify({"saludo": f"Hola {nombre}"})

@app.route('/estudiantes/api/v1/saludo-completo', methods=['GET'])
def saludo_completo():
    nombre = request.args.get('nombre')
    apellido = request.args.get('apellido')
    if not nombre or not apellido:
        return jsonify({"error": "Debe enviar nombre y apellido"}), 400
    return jsonify({"saludo": f"Hola {nombre} {apellido}"})

if __name__ == '__main__':
    app.run(debug=True)
