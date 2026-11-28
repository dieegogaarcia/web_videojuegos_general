"""Dependencias a instalar: pip install flask flask-sqlalchemy psycopg2-binary flask-jwt-extended requests python-dotenv
Mapa de instrucciones a seguir por la API dependiendo de la petición"""

from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, create_access_token, jwt_required
from flask_cors import CORS
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
CORS(app)       #Habilitar que Vue se comunique con Flask en el futuro.
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("CONEXION_POSTGRESQL")
app.config["JWT_SECRET_KEY"] = os.environ.get("PASSWORD")

#ORM: conecta la bbdd relacional con una app orientada a objetos
db = SQLAlchemy(app)       #Acceso a SQLALCHEMY_DATABASE_URI para usarlo después
jwt = JWTManager(app)      #Acceso a JWT_SECRET_KEY para comprobaciones posteriores

class Juego(db.Model):
    __tablename__ = "juegos"
    
    #Definimos columnas y sus tipos
    id = db.Column(db.Integer, primary_key = True)
    nombre = db.Column(db.String(100), nullable = False)
    descripcion = db.Column(db.Text, nullable = True)
    anyo = db.Column(db.Integer, nullable = False)
    imagen_url = db.Column(db.String(500), nullable = True)
    url_juego = db.Column(db.String(500), nullable = True)
    
    #Función auxiliar: traducir python a JSON para facilitarle trabajo a Flask
    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "anyo": self.anyo,
            "imagen_url": self.imagen_url,
            "url_juego": self.url_juego
        }
        
class Usuario(db.Model):
    __tablename__ = "usuarios"
    
    #Definimos cols y tipos
    id = db.Column(db.Integer, primary_key = True)
    usuario = db.Column(db.String(50), unique = True, nullable = False)
    password = db.Column(db.String(50), nullable = False)
    
#Si se hace un GET a /juegos se ejecuta lo de abajo    
@app.route("/juegos", methods=["GET"])
def obtener_juego():
    
    #Coger todo lo que hay en la tabla "juegos"
    juegos_bd = Juego.query.all()
    
    lista_juegos = [juego.to_dict() for juego in juegos_bd]
    
    #La lista y un código de que todo okey
    return jsonify(lista_juegos), 200


#Mandar usuario y contraseña a /login y que se ejecute lo de abajo
@app.route("/login", methods=["POST"])
def login():
    
    #Capturar JSON que envía el cliente
    datos = request.get_json()
    usuario_peticion = datos.get("usuario")
    password_peticion = datos.get("password")
    
    #Buscamos en la tabla usuarios una fila con esas credenciales.
    usuario_bd = Usuario.query.filter_by(usuario = usuario_peticion, password = password_peticion).first()
    
    if usuario_bd:
        token_acceso = create_access_token(identity=usuario_bd.usuario)
        return jsonify({"token": token_acceso}), 200
    else:
        return jsonify({"error": "Credenciales incorrectas"}), 401
    
#POST a juegos (añadir un juego a la bbdd)
@app.route("/juegos", methods=["POST"])
@jwt_required()     #Si el POST no viene con el token anterior NO se podrá hacer el post. Por eso configuramos el app.config al inicio.
def anadir_juego():
    #Capturar JSON que envía el cliente
    datos = request.get_json()
    
    #Nuevo juego usando la clase
    nuevo_juego = Juego(nombre = datos.get("nombre"), descripcion = datos.get("descripcion", ""), anyo = datos.get("anyo", ""), 
                        imagen_url = datos.get("imagen_url", ""), url_juego = datos.get("url_juego", ""))
    
    db.session.add(nuevo_juego)
    db.session.commit()     #Ejecuta el INSERT INTO
    
    return jsonify(nuevo_juego.to_dict()), 201

#PUT a juegos (modificar un juego)
@app.route("/juegos/<int:id>", methods=["PUT"])
@jwt_required()
def modificar_juego(id):
    
    #Buscar juego por su identificador
    juego_existente = db.session.get(Juego, id)
    
    if not juego_existente:
        return jsonify({"error": "Juego NO encontrado"}), 404
    
    #Capturar JSON que envía el cliente
    datos = request.get_json()
    
    #Actualizar el juego, usamos el valor antiguo si el usuario no ha especificado ningún valor para el campo. Prevenir errores
    #SQLAlchemy hace el UPDATE él solo
    juego_existente.nombre = datos.get("nombre", juego_existente.nombre)
    juego_existente.descripcion = datos.get("descripcion", juego_existente.descripcion)
    juego_existente.anyo = datos.get("anyo", juego_existente.anyo)
    juego_existente.imagen_url = datos.get("imagen_url", juego_existente.imagen_url)
    juego_existente.url_juego = datos.get("url_juego", juego_existente.url_juego)
    
    db.session.commit()
    
    return jsonify(juego_existente.to_dict()), 200

@app.route("/juegos/<int:id>", methods=["DELETE"])
@jwt_required()
def eliminar_juego(id):
    
    #Buscar juego por su identificador
    juego_existente = db.session.get(Juego, id)
    
    if not juego_existente:
        return jsonify({"error": "Juego NO encontrado"}), 404
    
    db.session.delete(juego_existente)
    db.session.commit()
    
    return jsonify({"mensaje": f"Juego con id {id} eliminado correctamente"}), 200

if __name__ == '__main__':
    
    #Abrimos el contexto para interactuar con la base de datos antes de que haya peticiones web
    with app.app_context():
        db.create_all() #Si la tabla no existe en Postgres, la crea.
        
        #Añadimos a la fuerza a varios usuarios para que se vea la diferencia de interfaz en la parte 3 de la práctica
        admin = Usuario.query.filter_by(usuario = "admin").first()
        
        if not admin:
            nuevo_admin = Usuario(usuario = "admin", password = "1234")
            db.session.add(nuevo_admin)
            db.session.commit()
            print("Usuario 'admin' inyectado en la bbdd por defecto")
            
        usuario1 = Usuario.query.filter_by(usuario = "pedro").first()
                
        if not usuario1:
            nuevo_u = Usuario(usuario = "pedro", password = "5678")
            db.session.add(nuevo_u)
            db.session.commit()
            print("Usuario 'pedro' inyectado en la bbdd por defecto")
            
        usuario2 = Usuario.query.filter_by(usuario = "maria").first()
        
        if not usuario2:
            nuevo_u = Usuario(usuario = "maria", password = "3456")
            db.session.add(nuevo_u)
            db.session.commit()
            print("Usuario 'maria' inyectado en la bbdd por defecto")
    
    #Arrancamos el servidor en modo desarrollo
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
