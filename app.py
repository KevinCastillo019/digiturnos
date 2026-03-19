from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# --------- ESTRUCTURA ---------

class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None

class ListaEnlazada:
    def __init__(self):
        self.cabeza = None
        self.cola = None

    def insertarfinal(self, dato):
        nuevo = Nodo(dato)
        if not self.cabeza:
            self.cabeza = nuevo
            self.cola = nuevo
            return

        self.cola.siguiente = nuevo
        nuevo.anterior = self.cola
        self.cola = nuevo

    def eliminar_inicio(self):
        if not self.cabeza:
            return None

        dato = self.cabeza.dato

        if self.cabeza == self.cola:
            self.cabeza = None
            self.cola = None
        else:
            self.cabeza = self.cabeza.siguiente
            self.cabeza.anterior = None

        return dato

    def obtener_lista(self):
        lista = []
        actual = self.cabeza
        while actual:
            lista.append(actual.dato)
            actual = actual.siguiente
        return lista

    def esta_vacia(self):
        return self.cabeza is None



caja_prioridad = ListaEnlazada()
caja_normal = ListaEnlazada()

asesoria_prioridad = ListaEnlazada()
asesoria_normal = ListaEnlazada()

contador_caja = 1
contador_asesoria = 1

ultimo_caja = None
ultimo_asesoria = None



def tamaño_lista(lista):
    return len(lista.obtener_lista())


@app.route('/')
def inicio():
    return render_template(
        'index.html',
        caja_p=caja_prioridad.obtener_lista(),
        caja_n=caja_normal.obtener_lista(),
        asesoria_p=asesoria_prioridad.obtener_lista(),
        asesoria_n=asesoria_normal.obtener_lista(),
        ultimo_caja=ultimo_caja,
        ultimo_asesoria=ultimo_asesoria,
        total_caja=tamaño_lista(caja_prioridad) + tamaño_lista(caja_normal),
        total_asesoria=tamaño_lista(asesoria_prioridad) + tamaño_lista(asesoria_normal)
    )

@app.route('/preview_turno', methods=['POST'])
def preview_turno():
    nombre = request.form['nombre']
    tipo = request.form['tipo']
    prioridad = request.form['prioridad']

    return render_template(
        'confirmar.html',
        nombre=nombre,
        tipo=tipo,
        prioridad=prioridad
    )

@app.route('/sacar_turno', methods=['POST'])
def sacar_turno():
    global contador_caja, contador_asesoria

    nombre = request.form['nombre']
    tipo = request.form['tipo']
    prioridad = request.form['prioridad']

    if tipo == "caja":
        turno = f"C-{contador_caja:03}"
        contador_caja += 1

        dato = {
            "turno": turno,
            "nombre": nombre,
            "tipo": tipo,
            "prioridad": prioridad
        }

        if prioridad != "normal":
            caja_prioridad.insertarfinal(dato)
        else:
            caja_normal.insertarfinal(dato)

    elif tipo == "asesoria":
        turno = f"A-{contador_asesoria:03}"
        contador_asesoria += 1

        dato = {
            "turno": turno,
            "nombre": nombre,
            "tipo": tipo,
            "prioridad": prioridad
        }

        if prioridad != "normal":
            asesoria_prioridad.insertarfinal(dato)
        else:
            asesoria_normal.insertarfinal(dato)

    return redirect('/')



@app.route('/atender_caja')
def atender_caja():
    global ultimo_caja

    if not caja_prioridad.esta_vacia():
        ultimo_caja = caja_prioridad.eliminar_inicio()
    else:
        ultimo_caja = caja_normal.eliminar_inicio()

    return redirect('/')


@app.route('/atender_asesoria')
def atender_asesoria():
    global ultimo_asesoria

    if not asesoria_prioridad.esta_vacia():
        ultimo_asesoria = asesoria_prioridad.eliminar_inicio()
    else:
        ultimo_asesoria = asesoria_normal.eliminar_inicio()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)