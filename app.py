from flask import Flask, render_template, request, redirect, url_for
from coneccion_bd import obtener_conexion
from consultas import insertar, consulta
from appcalculadora import *

app = Flask(__name__)


@app.route("/")
def inicio():
    if request.method == "GET":
        habilidad = "SELECT * FROM habilidades"
        habilidades = consulta(habilidad)
    return render_template("index.html", index=True, habilidades=habilidades)

@app.route("/habilidades")
def procesar_habilidades():
    return render_template("habilidades.html")

@app.route("/contacto")
def contacto():
    return render_template("contacto.html")
    
@app.route("/contactar", methods=["POST"])
def procesar_contacto():
    nombre = request.form.get("nombre")
    celular = request.form.get("celular")
    email = request.form.get("email")
    mensaje = request.form.get("mensaje")
    query = ("INSERT INTO mensajes (nombre, celular, email, mensaje) VALUES (%s, %s, %s, %s)")
    parametros = (nombre, celular, email, mensaje)
    respuesta = insertar(query, parametros)
    return redirect(url_for("mostrar_mensajes"))

@app.route("/proyectos")
def proyectos():
    if request.method == "GET":
        proyecto = "SELECT * FROM proyectos"
        proyectos = consulta(proyecto)
    return render_template("proyectos.html", proyecto=True, proyectos=proyectos)




@app.route("/acercademi")
def acerca():
    if request.method == "GET":
        acerca = "SELECT * FROM acerca_de_mi" 
        acercad = consulta(acerca)
    return render_template("acercademi.html", acerca=True, acercad=acercad)




@app.route("/mensajes")
def mostrar_mensajes():
    query = "SELECT * FROM mensajes"
    mensaje = consulta(query)
    return render_template("mensajes.html", mensajes=mensaje)





@app.route("/admin", methods=["GET", "POST"])
def admins():
    return render_template("admin.html")

@app.route("/habilidadesf")
def habilidadesf():
    return render_template("formularios/habilidadesf.html")

@app.route("/proyectosf")
def proyectosf():
    return render_template("formularios/proyectosf.html")

@app.route("/acercademif")
def acercademif():
    return render_template("formularios/acercademif.html")

@app.route("/procesar_proyectos", methods=["POST"])
def procesar_proyectosf():
    nombre = request.form.get("nombre")
    Icono = request.form.get("icono")
    Descripcion = request.form.get("descripcion")
    query = ("INSERT INTO proyectos (nombre, descripcion, icono) VALUES (%s, %s, %s)")
    parametros = (nombre, Descripcion,Icono)
    respuesta = insertar(query, parametros)
    return redirect(url_for("proyectos"))


@app.route("/procesar_habilidades", methods=["POST",])
def procesar_habilidade():
    nombre = request.form.get("nombre")
    Descripcion = request.form.get("descripcion")
    Icono = request.form.get("svg")
    query = ("INSERT INTO habilidades (nombre, descripcion, svg) VALUES (%s, %s, %s)")
    parametros = (nombre, Icono, Descripcion)
    respuesta = insertar(query, parametros)
    return redirect(url_for("inicio"))


@app.route("/procesaracercademi", methods=["POST", "GET"])
def acercayo():
    
    if request.method =="POST":
        rol = request.form.get("rol")
        descripcion = request.form.get("descripcion")
        perfil_profesional = request.form.get("perfil")
        experiencia_laboral = request.form.get("experiencia")

        query = (
            "UPDATE acerca_de_mi SET rol = %s, descripcion = %s, perfil_profesional = %s, experiencia_laboral = %s WHERE id = 1"
        )
        parametros = (rol, descripcion, perfil_profesional, experiencia_laboral)
        respuesta = insertar(query, parametros)
        return render_template("acercademi.html", respuesta=respuesta)

    resultado = consulta("SELECT * FROM acerca_de_mi WHERE id = 1")
    print(resultado )
    return render_template("formularios/acercademif.html", r=resultado)



@app.route("/login", methods=["GET", "POST"])
def admin():
    if request.method=="POST":
        usuario = request.form.get("usuario")
        password = request.form.get("contraseña")
        query = "SELECT * FROM usuarios WHERE nombre = %s AND contraseña = %s"
        resultado = consulta(query, (usuario, password))

        if resultado:
            return redirect("/admin")
        else:
            mensaje=" usuario o contraseña incorrecta"
    return render_template("login.html")



app.run(debug=True)
