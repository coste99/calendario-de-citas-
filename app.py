from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# --- Crear la base de datos ---
def init_db():
    conn = sqlite3.connect("agenda.db")
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS citas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT NOT NULL,
            servicio TEXT NOT NULL,
            fecha TEXT NOT NULL,
            hora TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# --- Ruta principal ---
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nombre = request.form["nombre"]
        telefono = request.form["telefono"]
        servicio = request.form["servicio"]
        fecha = request.form["fecha"]
        hora = request.form["hora"]

        conn = sqlite3.connect("agenda.db")
        c = conn.cursor()
        c.execute("INSERT INTO citas (nombre, servicio, fecha, hora) VALUES (?, ?, ?, ?)",
                  (nombre, telefono, servicio, fecha, hora))
        conn.commit()
        conn.close()

        return redirect("/")

    conn = sqlite3.connect("agenda.db")
    c = conn.cursor()
    c.execute("SELECT * FROM citas ORDER BY fecha, hora")
    citas = c.fetchall()
    conn.close()

    return render_template("index.html", citas=citas)

if __name__ == "__main__":
    app.run(debug=True)