# Mini Proyecto: API de Pokémon 👾

Esta es una API RESTful (CRUD) desarrollada con Flask para gestionar un catálogo de Pokémon. La información se mantiene almacenada en memoria mientras la aplicación está en ejecución.

Este proyecto fue desarrollado como entregable para el curso de DevOps.

## 🛠️ Instalación de dependencias

Para poder ejecutar este proyecto, es necesario tener Python instalado y descargar Flask. Ejecuta el siguiente comando en tu terminal:

pip install flask

🚀 Cómo ejecutar la API

Para levantar el servidor local, simplemente ejecuta el archivo principal desde tu terminal:

python app.py

Por defecto, el servidor estará corriendo en http://127.0.0.1:5000/.

📌 Rutas de la API y Ejemplos de Uso

La API se comunica recibiendo y enviando datos en formato JSON.

1. Listar todos los Pokémon
Método: GET
Ruta: /pokemons
Descripción: Devuelve la lista completa de Pokémon en memoria.

2. Obtener un Pokémon por ID
Método: GET
Ruta: /pokemons/<id>
Descripción: Busca y devuelve los detalles de un Pokémon específico.
Ejemplo: GET /pokemons/1 (Devuelve los datos de Pikachu).

3. Crear un nuevo Pokémon
Método: POST
Ruta: /pokemons
Descripción: Crea un nuevo registro. El ID se asigna automáticamente.

4. Actualizar un Pokémon existente
Método: PUT
Ruta: /pokemons/<id>
Descripción: Sobreescribe los datos de un Pokémon existente.
Ejemplo: PUT /pokemons/1

5. Eliminar un Pokémon
Método: DELETE
Ruta: /pokemons/<id>
Descripción: Elimina de la memoria al Pokémon correspondiente al ID indicado.
Ejemplo: DELETE /pokemons/1
