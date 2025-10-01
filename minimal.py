from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///graduates.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class GraduateModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    last_name = db.Column(db.String(120), nullable=False)
    first_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(200))

@app.route("/")
def home():
    return "<h1>Минимальная версия работает!</h1>"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    print("✅ Сервер запущен: http://127.0.0.1:5000")
    app.run(debug=True)