import unittest
from app import Usuario, app, db


class AppTestCase(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        app.config["WTF_CSRF_ENABLED"] = False
        app.config["SECRET_KEY"] = "clave-secreta-de-prueba"  # <--- Agrega esta línea
        self.app = app.test_client()
        with app.app_context():
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_inicio(self):
        respuesta = self.app.get("/")
        self.assertEqual(respuesta.status_code, 200)

    def test_registro_usuario(self):
        respuesta = self.app.post(
            "/contacto",
            data={"nombre": "Prueba", "correo": "prueba@correo.com"},
            follow_redirects=True,
        )
        self.assertEqual(respuesta.status_code, 200)
        with app.app_context():
            usuario = Usuario.query.filter_by(correo="prueba@correo.com").first()
            self.assertIsNotNone(usuario)


if __name__ == "__main__":
    unittest.main()
