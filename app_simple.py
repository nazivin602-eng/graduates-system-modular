#!/usr/bin/env python
# -*- coding: utf-8 -*-

from flask import Flask, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///graduates.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# Модели
class GraduateModel(db.Model):
    __tablename__ = "graduates"
    id = db.Column(db.Integer, primary_key=True)
    last_name = db.Column(db.String(120), nullable=False)
    first_name = db.Column(db.String(120), nullable=False)
    middle_name = db.Column(db.String(120))
    email = db.Column(db.String(200))
    phone = db.Column(db.String(50))

    def get_full_name(self):
        name_parts = [self.last_name, self.first_name, self.middle_name or ""]
        return " ".join(part for part in name_parts if part).strip()

class EmployerModel(db.Model):
    __tablename__ = "employers"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(300), nullable=False)
    industry = db.Column(db.String(200))
    contact_person = db.Column(db.String(200))
    contact_phone = db.Column(db.String(100))
    email = db.Column(db.String(200))

# Сервисы (бизнес-логика)
class GraduateService:
    def __init__(self):
        self.db = db
    
    def create_graduate(self, graduate_data):
        graduate = GraduateModel(
            last_name=graduate_data["last_name"],
            first_name=graduate_data["first_name"],
            middle_name=graduate_data.get("middle_name"),
            email=graduate_data.get("email"),
            phone=graduate_data.get("phone")
        )
        self.db.session.add(graduate)
        self.db.session.commit()
        return graduate
    
    def get_all_graduates(self):
        return GraduateModel.query.all()
    
    def search_graduates(self, search_term):
        return GraduateModel.query.filter(
            (GraduateModel.last_name.ilike(f"%{search_term}%")) |
            (GraduateModel.first_name.ilike(f"%{search_term}%")) |
            (GraduateModel.email.ilike(f"%{search_term}%"))
        ).all()

class EmployerService:
    def __init__(self):
        self.db = db
    
    def create_employer(self, employer_data):
        employer = EmployerModel(
            name=employer_data["name"],
            industry=employer_data.get("industry"),
            contact_person=employer_data.get("contact_person"),
            contact_phone=employer_data.get("contact_phone"),
            email=employer_data.get("email")
        )
        self.db.session.add(employer)
        self.db.session.commit()
        return employer
    
    def get_all_employers(self):
        return EmployerModel.query.all()

# Инициализация сервисов
graduate_service = GraduateService()
employer_service = EmployerService()

# Маршруты
@app.route("/")
def main_page():
    return """
    <!DOCTYPE html>
    <html>
    <head><title>АИС Выпускники</title><meta charset="utf-8"></head>
    <body>
        <h1>АИС Выпускники колледжа</h1>
        <p>Модульная версия - Упрощенная</p>
        <ul>
            <li><a href="/initialize-database">Инициализировать БД</a></li>
            <li><a href="/graduates">Список выпускников</a></li>
            <li><a href="/add-graduate">Добавить выпускника</a></li>
            <li><a href="/employers">Работодатели</a></li>
            <li><a href="/search">Поиск</a></li>
        </ul>
    </body>
    </html>
    """

@app.route("/initialize-database")
def initialize_db():
    db.drop_all()
    db.create_all()
    
    # Тестовые данные
    employer_service.create_employer({
        "name": "OOO Alpha Technologies",
        "industry": "IT",
        "contact_person": "Иван Иванов",
        "contact_phone": "+7-900-000-00-01",
        "email": "hr@alpha.ru"
    })
    
    return """
    <!DOCTYPE html>
    <html>
    <head><title>Инициализация</title></head>
    <body>
        <h2>База данных инициализирована!</h2>
        <p><a href="/">На главную</a></p>
    </body>
    </html>
    """

@app.route("/graduates")
def show_graduates():
    graduates = graduate_service.get_all_graduates()
    
    if not graduates:
        return """
        <!DOCTYPE html>
        <html>
        <head><title>Выпускники</title></head>
        <body>
            <h2>Нет выпускников</h2>
            <p><a href="/add-graduate">Добавить первого</a></p>
        </body>
        </html>
        """
    
    html = """
    <!DOCTYPE html>
    <html>
    <head><title>Выпускники</title></head>
    <body>
        <h2>Список выпускников</h2>
        <ul>
    """
    
    for g in graduates:
        html += f"<li>{g.get_full_name()} - {g.email or 'нет email'}</li>"
    
    html += """
        </ul>
        <p><a href="/add-graduate">Добавить выпускника</a></p>
        <p><a href="/">На главную</a></p>
    </body>
    </html>
    """
    
    return html

@app.route("/add-graduate", methods=["GET", "POST"])
def add_graduate():
    if request.method == "POST":
        last_name = request.form.get("last_name", "").strip()
        first_name = request.form.get("first_name", "").strip()
        email = request.form.get("email", "").strip()
        
        if not last_name or not first_name:
            return "Ошибка: Фамилия и имя обязательны", 400
        
        try:
            graduate_service.create_graduate({
                "last_name": last_name,
                "first_name": first_name,
                "email": email
            })
            return redirect("/graduates")
        except Exception as e:
            return f"Ошибка: {str(e)}", 500
    
    return """
    <!DOCTYPE html>
    <html>
    <head><title>Добавить выпускника</title></head>
    <body>
        <h2>Добавить выпускника</h2>
        <form method="POST">
            <p>Фамилия: <input type="text" name="last_name" required></p>
            <p>Имя: <input type="text" name="first_name" required></p>
            <p>Email: <input type="email" name="email"></p>
            <button type="submit">Сохранить</button>
        </form>
        <p><a href="/graduates">К списку</a></p>
    </body>
    </html>
    """

@app.route("/employers")
def show_employers():
    employers = employer_service.get_all_employers()
    
    html = """
    <!DOCTYPE html>
    <html>
    <head><title>Работодатели</title></head>
    <body>
        <h2>Список работодателей</h2>
    """
    
    if employers:
        html += "<ul>"
        for e in employers:
            html += f"<li>{e.name} - {e.industry}</li>"
        html += "</ul>"
    else:
        html += "<p>Нет работодателей</p>"
    
    html += "<p><a href='/'>На главную</a></p></body></html>"
    return html

@app.route("/search", methods=["GET", "POST"])
def search():
    results = []
    query = ""
    
    if request.method == "POST":
        query = request.form.get("q", "").strip()
        if query:
            results = graduate_service.search_graduates(query)
    
    html = """
    <!DOCTYPE html>
    <html>
    <head><title>Поиск</title></head>
    <body>
        <h2>Поиск выпускников</h2>
        <form method="POST">
            <input type="text" name="q" placeholder="Поиск..." value="{{ query }}">
            <button type="submit">Найти</button>
        </form>
    """
    
    if results:
        html += "<h3>Результаты:</h3><ul>"
        for g in results:
            html += f"<li>{g.get_full_name()} - {g.email or 'нет email'}</li>"
        html += "</ul>"
    elif query:
        html += "<p>Ничего не найдено</p>"
    
    html += "<p><a href='/'>На главную</a></p></body></html>"
    return html.replace("{{ query }}", query)

if __name__ == "__main__":
    print("=" * 50)
    print("АИС Выпускники - Упрощенная модульная версия")
    print("Сервер: http://127.0.0.1:5000")
    print("=" * 50)
    
    with app.app_context():
        db.create_all()
    
    app.run(host="127.0.0.1", port=5000, debug=True)