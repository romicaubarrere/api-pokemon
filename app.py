from flask import Flask, jsonify, request

app = Flask(__name__)

# Ruta raíz
@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "mensaje": "Bienvenido a la API Pokémon",
        "rutas": {
            "GET /pokemons": "Listar todos los pokémon",
            "POST /pokemons": "Crear un nuevo pokémon",
            "GET /pokemons/<id>": "Obtener un pokémon específico",
            "PUT /pokemons/<id>": "Actualizar un pokémon",
            "DELETE /pokemons/<id>": "Eliminar un pokémon"
        }
    })

pokemons = [
    {
        "id": 1,
        "nombre": "Pikachu",
        "imagen": "https://link_a_imagen_de_pikachu.jpg",
        "caracteristicas": {
            "peso": 6.0,
            "altura": 0.4,
            "fuerza": 55,
            "edad": 5
        },
        "habilidades": ["Impactrueno", "Cola férrea"],
        "tipo": "Eléctrico",
        "habitat": "Bosques"
    }
]

# 1. listar todos los pokémon
@app.route('/pokemons', methods=['GET'])
def get_pokemons():
    # retorna la lista completa en formato json
    return jsonify(pokemons)

# 2. crear un nuevo pokémon
@app.route('/pokemons', methods=['POST'])
def create_pokemon():
    # lee los datos json enviados en el request
    data = request.get_json()
    
    # calcula un nuevo id sumando 1 al id del último elemento
    if len(pokemons) > 0:
        nuevo_id = pokemons[-1]['id'] + 1
    else:
        nuevo_id = 1
        
    # arma el nuevo diccionario respetando la estructura requerida
    nuevo_pokemon = {
        "id": nuevo_id,
        "nombre": data.get("nombre"),
        "imagen": data.get("imagen"),
        "caracteristicas": data.get("caracteristicas"),
        "habilidades": data.get("habilidades"),
        "tipo": data.get("tipo"),
        "habitat": data.get("habitat")
    }
    
    # lo guarda en la lista en memoria
    pokemons.append(nuevo_pokemon)
    
    # retorna el pokémon creado y el código de estado 201 (creado)
    return jsonify(nuevo_pokemon), 201

# 3. mostrar un pokémon específico por su id
@app.route('/pokemons/<int:id>', methods=['GET'])
def get_pokemon(id):
    # busca en la lista el pokémon que coincida con el id
    for p in pokemons:
        if p['id'] == id:
            return jsonify(p)
            
    # si el ciclo termina y no lo encuentra, devuelve error 404
    return jsonify({"mensaje": "pokémon no encontrado"}), 404

# 4. actualizar un pokémon específico por su id
@app.route('/pokemons/<int:id>', methods=['PUT'])
def update_pokemon(id):
    data = request.get_json()
    
    # busca el pokémon y sobreescribe sus datos con los nuevos
    for p in pokemons:
        if p['id'] == id:
            p['nombre'] = data.get("nombre", p['nombre'])
            p['imagen'] = data.get("imagen", p['imagen'])
            p['caracteristicas'] = data.get("caracteristicas", p['caracteristicas'])
            p['habilidades'] = data.get("habilidades", p['habilidades'])
            p['tipo'] = data.get("tipo", p['tipo'])
            p['habitat'] = data.get("habitat", p['habitat'])
            return jsonify(p)
            
    # si no lo encuentra, devuelve error 404
    return jsonify({"mensaje": "pokémon no encontrado"}), 404

# 5. borrar un pokémon específico por su id
@app.route('/pokemons/<int:id>', methods=['DELETE'])
def delete_pokemon(id):
    # busca el pokémon por id
    for p in pokemons:
        if p['id'] == id:
            # lo remueve de la lista
            pokemons.remove(p)
            return jsonify({"mensaje": "pokémon eliminado con éxito"})
            
    # si no lo encuentra, devuelve error 404
    return jsonify({"mensaje": "pokémon no encontrado"}), 404


if __name__ == '__main__':
    app.run(debug=True)