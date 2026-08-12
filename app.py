import json
import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

ARCHIVO_DATOS = "tareas.json"

def cargar_tareas():
    if os.path.exists(ARCHIVO_DATOS):
        with open(ARCHIVO_DATOS, "r", encoding="utf-8") as f:
            return json.load(f)
    return [
        {"texto": "Aprender Python", "completada": False},
        {"texto": "Crear mi primera app web", "completada": True}
    ]

def guardar_tareas(lista_tareas):
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
        json.dump(lista_tareas, f, ensure_ascii=False, indent=4)

@app.route('/')
def inicio():
    tareas = cargar_tareas()
    return render_template('index.html', lista_tareas=tareas)

@app.route('/agregar', methods=['POST'])
def agregar():
    nueva_tarea = request.form.get('tarea')
    if nueva_tarea:
        tareas = cargar_tareas()
        tareas.append({"texto": nueva_tarea, "completada": False})
        guardar_tareas(tareas)
    return redirect(url_for('inicio'))

@app.route('/completar/<int:indice>')
def completar(indice):
    tareas = cargar_tareas()
    if 0 <= indice < len(tareas):
        tareas[indice]["completada"] = not tareas[indice]["completada"]
        guardar_tareas(tareas)
    return redirect(url_for('inicio'))

@app.route('/eliminar/<int:indice>')
def eliminar(indice):
    tareas = cargar_tareas()
    if 0 <= indice < len(tareas):
        tareas.pop(indice)
        guardar_tareas(tareas)
    return redirect(url_for('inicio'))

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)


