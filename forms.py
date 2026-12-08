from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email  # <--- Asegúrate de incluir Email aquí

class ContactoForm(FlaskForm):
    correo = StringField(
        "Correo",
        validators=[
            DataRequired(message="Escribe tu correo"),
            Email(message="Escribe un correo válido, por ejemplo ana@correo.com"),
        ],
    )
    password = PasswordField(
        "Contraseña", validators=[DataRequired(message="Escribe tu contraseña")]
    )
    enviar = SubmitField("Iniciar Sesión")