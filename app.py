import os
from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, url_for
from flask_bootstrap import Bootstrap5
from flask_migrate import Migrate
from models import Tarea, Usuario, db
from forms import ContactoForm
from werkzeug.security import check_password_hash
from werkzeug.security import generate_password_hash

basedir = os.path.abspath(os.path.dirname(__file__))



app = Flask(__name__, template_folder="templates", static_folder="static")

app.config["SECRET_KEY"] = "clave_secreta_super_segura"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///proyecto2.db"

bootstrap = Bootstrap5(app)
db.init_app(app)
migrate = Migrate(app, db)

with app.app_context():
    db.create_all()

@app.route("/crear-usuario-prueba")
def crear_usuario():
  existe = Usuario.query.filter_by(correo="alin@gmail.com").first()
  if not existe:
    hash_pass = generate_password_hash("2026")
    nuevo = Usuario(
        nombre="alin", correo="alin@gmail.com", password_hash=hash_pass
    )
    db.session.add(nuevo)
    db.session.commit()
    return "¡Usuario de prueba creado con éxito! Ya puedes ir a Iniciar Sesión."
  return "El usuario ya existía en la base de datos."

with app.app_context():
    db.create_all()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html", proyecto="Mi primera app Flask")


from werkzeug.security import check_password_hash  # Asegúrate de tener esta importación arriba


@app.route("/contacto", methods=["GET", "POST"])
def contacto():
  form = ContactoForm()
  if form.validate_on_submit():
    usuario = Usuario.query.filter_by(correo=form.correo.data).first()

    if usuario and check_password_hash(
        usuario.password_hash, form.password.data
    ):
      flash(f"¡Bienvenido {usuario.nombre}!", "success")
      return redirect(url_for("about"))
    else:
      # Este es el mensaje de alerta si fallan los datos:
      flash("Correo o contraseña incorrectos", "danger")

  return render_template("contacto.html", form=form)


@app.route("/usuarios")
def usuarios():
    lista = Usuario.query.order_by(Usuario.id).all()
    return render_template("usuarios.html", usuarios=lista)


if __name__ == "__main__":
    app.run(debug=True)
