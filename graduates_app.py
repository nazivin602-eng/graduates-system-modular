#!/usr/bin/env python
# -*- coding: utf-8 -*-

from flask import Flask, Blueprint, request, redirect
from flask_sqlalchemy import SQLAlchemy
import os

# ==================== ИНИЦИАЛИЗАЦИЯ ====================
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///graduates.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

print(" Модульная архитектура загружена")

# ==================== МОДЕЛИ (СЛОЙ ДАННЫХ) ====================
class GraduateModel(db.Model):
    """Модель выпускника"""
    __tablename__ = "graduates"
    
    id = db.Column(db.Integer, primary_key=True)
    last_name = db.Column(db.String(120), nullable=False)
    first_name = db.Column(db.String(120), nullable=False)
    middle_name = db.Column(db.String(120))
    email = db.Column(db.String(200))
    phone = db.Column(db.String(50))
    address = db.Column(db.String(300))

    def get_full_name(self):
        parts = [self.last_name, self.first_name, self.middle_name or ""]
        return " ".join(part for part in parts if part).strip()

class EmployerModel(db.Model):
    """Модель работодателя"""
    __tablename__ = "employers"
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(300), nullable=False)
    industry = db.Column(db.String(200))
    contact_person = db.Column(db.String(200))
    contact_phone = db.Column(db.String(100))
    email = db.Column(db.String(200))

print(" Модели данных созданы")

# ==================== СЕРВИСЫ (БИЗНЕС-ЛОГИКА) ====================
class GraduateService:
    """Сервис для работы с выпускниками"""
    
    def __init__(self, db_session):
        self.db = db_session
    
    def create_graduate(self, data):
        graduate = GraduateModel(
            last_name=data["last_name"],
            first_name=data["first_name"],
            middle_name=data.get("middle_name"),
            email=data.get("email"),
            phone=data.get("phone"),
            address=data.get("address")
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
    
    def get_statistics(self):
        total = GraduateModel.query.count()
        return {"total": total, "message": f"Всего выпускников: {total}"}

class EmployerService:
    """Сервис для работы с работодателями"""
    
    def __init__(self, db_session):
        self.db = db_session
    
    def create_employer(self, data):
        employer = EmployerModel(
            name=data["name"],
            industry=data.get("industry"),
            contact_person=data.get("contact_person"),
            contact_phone=data.get("contact_phone"),
            email=data.get("email")
        )
        self.db.session.add(employer)
        self.db.session.commit()
        return employer
    
    def get_all_employers(self):
        return EmployerModel.query.all()
    
    def get_statistics(self):
        total = EmployerModel.query.count()
        return {"total": total, "message": f"Всего работодателей: {total}"}

print(" Сервисы бизнес-логики созданы")

# ==================== ИНИЦИАЛИЗАЦИЯ СЕРВИСОВ ====================
graduate_service = GraduateService(db)
employer_service = EmployerService(db)

# ==================== BLUEPRINTS (ПРЕЗЕНТАЦИОННЫЙ СЛОЙ) ====================

# Blueprint для выпускников
graduates_bp = Blueprint('graduates', __name__)

@graduates_bp.route("/graduates")
def show_graduates():
    graduates = graduate_service.get_all_graduates()
    
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Выпускники</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .graduate-item { padding: 10px; border-bottom: 1px solid #eee; }
        </style>
    </head>
    <body>
        <h2> Список выпускников</h2>
    """
    
    if graduates:
        html += "<div>"
        for g in graduates:
            html += f"""
            <div class="graduate-item">
                <strong>{g.get_full_name()}</strong> - {g.email or 'нет email'}
                <small>(ID: {g.id})</small>
            </div>
            """
        html += "</div>"
    else:
        html += "<p>Нет выпускников в базе данных</p>"
    
    html += """
        <p><a href="/add-graduate"> Добавить выпускника</a></p>
        <p><a href="/"> На главную</a></p>
    </body>
    </html>
    """
    return html

@graduates_bp.route("/add-graduate", methods=["GET", "POST"])
def add_graduate():
    if request.method == "POST":
        last_name = request.form.get("last_name", "").strip()
        first_name = request.form.get("first_name", "").strip()
        email = request.form.get("email", "").strip()
        
        if not last_name or not first_name:
            return """
            <!DOCTYPE html>
            <html>
            <head><title>Ошибка</title></head>
            <body>
                <h2 style="color: red;"> Ошибка: Фамилия и имя обязательны</h2>
                <p><a href="/add-graduate">↩ Назад к форме</a></p>
            </body>
            </html>
            """, 400
        
        try:
            graduate_service.create_graduate({
                "last_name": last_name,
                "first_name": first_name,
                "email": email
            })
            return redirect("/graduates")
        except Exception as e:
            return f"""
            <!DOCTYPE html>
            <html>
            <head><title>Ошибка</title></head>
            <body>
                <h2 style="color: red;"> Ошибка при сохранении</h2>
                <p>{str(e)}</p>
                <p><a href="/add-graduate">↩ Назад к форме</a></p>
            </body>
            </html>
            """, 500
    
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Добавить выпускника</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .form-group { margin: 15px 0; }
            input[type="text"], input[type="email"] { 
                padding: 8px; width: 300px; border: 1px solid #ddd; 
            }
            button { padding: 10px 20px; background: #3498db; color: white; border: none; }
        </style>
    </head>
    <body>
        <h2> Добавить выпускника</h2>
        <form method="POST">
            <div class="form-group">
                <label>Фамилия: <input type="text" name="last_name" required></label>
            </div>
            <div class="form-group">
                <label>Имя: <input type="text" name="first_name" required></label>
            </div>
            <div class="form-group">
                <label>Email: <input type="email" name="email"></label>
            </div>
            <button type="submit"> Сохранить выпускника</button>
        </form>
        <p><a href="/graduates"> К списку выпускников</a></p>
    </body>
    </html>
    """

# Blueprint для работодателей
employers_bp = Blueprint('employers', __name__)

@employers_bp.route("/employers")
def show_employers():
    employers = employer_service.get_all_employers()
    
    html = """
    <!DOCTYPE html>
    <html>
    <head><title>Работодатели</title></head>
    <body>
        <h2> Список работодателей</h2>
    """
    
    if employers:
        html += "<ul>"
        for e in employers:
            html += f"""
            <li>
                <strong>{e.name}</strong> - {e.industry or 'не указана'}
                <br>Контакт: {e.contact_person or 'не указан'}
                <small>(ID: {e.id})</small>
            </li>
            """
        html += "</ul>"
    else:
        html += "<p>Нет работодателей в базе данных</p>"
    
    html += "<p><a href='/'> На главную</a></p></body></html>"
    return html

# Blueprint для поиска
search_bp = Blueprint('search', __name__)

@search_bp.route("/search", methods=["GET", "POST"])
def search_graduates():
    results = []
    query = ""
    
    if request.method == "POST":
        query = request.form.get("q", "").strip()
        if query:
            results = graduate_service.search_graduates(query)
    
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Поиск</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            input[type="text"] { padding: 8px; width: 300px; }
            button { padding: 8px 16px; }
        </style>
    </head>
    <body>
        <h2> Поиск выпускников</h2>
        <form method="POST">
            <input type="text" name="q" placeholder="Введите ФИО, email..." value="{{QUERY}}">
            <button type="submit"> Найти</button>
        </form>
    """
    
    if results:
        html += "<h3> Результаты поиска:</h3><ul>"
        for g in results:
            html += f"<li><strong>{g.get_full_name()}</strong> - {g.email or 'нет email'}</li>"
        html += "</ul>"
    elif query:
        html += "<p> Ничего не найдено</p>"
    
    html += "<p><a href='/'> На главную</a></p></body></html>"
    return html.replace("{{QUERY}}", query)

print(" Blueprints созданы")

# ==================== ГЛАВНЫЕ МАРШРУТЫ ====================
def initialize_sample_data():
    """Инициализация тестовых данных"""
    # Удаляем старую базу данных если существует
    if os.path.exists("graduates.db"):
        os.remove("graduates.db")
        print(" Старая база данных удалена")
    
    # Создаем новую базу с правильной структурой
    db.drop_all()
    db.create_all()
    
    # Тестовый работодатель
    employer_service.create_employer({
        "name": "OOO Alpha Technologies",
        "industry": "Информационные технологии",
        "contact_person": "Иван Иванов",
        "contact_phone": "+7-900-000-00-01",
        "email": "hr@alpha-tech.ru"
    })
    
    # Тестовые выпускники
    graduate_service.create_graduate({
        "last_name": "Иванов",
        "first_name": "Петр",
        "middle_name": "Сергеевич",
        "email": "ivanov@example.com"
    })
    
    graduate_service.create_graduate({
        "last_name": "Петрова",
        "first_name": "Мария", 
        "middle_name": "Ивановна",
        "email": "petrova@example.com"
    })
    
    print(" Тестовые данные созданы")

@app.route("/")
def main_page():
    try:
        grad_stats = graduate_service.get_statistics()
        emp_stats = employer_service.get_statistics()
        
        return f"""
        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <title>АИС Выпускники</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                h1 {{ color: #2c3e50; }}
                ul {{ list-style: none; padding: 0; }}
                li {{ margin: 15px 0; }}
                a {{ text-decoration: none; color: #3498db; font-size: 18px; }}
                a:hover {{ color: #2980b9; }}
                .container {{ max-width: 800px; margin: 0 auto; }}
                .module {{ background: #f8f9fa; padding: 25px; margin: 20px 0; border-radius: 10px; }}
                .stats {{ background: #e8f4fd; padding: 15px; border-radius: 5px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1> АИС Выпускники колледжа</h1>
                <p><strong>Модульная архитектура в одном файле</strong></p>
                
                <div class="stats">
                    <p><strong> Статистика системы:</strong></p>
                    <p>• {grad_stats['message']}</p>
                    <p>• {emp_stats['message']}</p>
                </div>
                
                <div class="module">
                    <h2> Быстрый старт:</h2>
                    <ul>
                        <li> <a href="/init-db">Инициализировать базу данных</a> (тестовые данные)</li>
                    </ul>
                </div>
                
                <div class="module">
                    <h2> Основные модули:</h2>
                    <ul>
                        <li> <a href="/graduates">Модуль выпускников</a></li>
                        <li> <a href="/employers">Модуль работодателей</a></li>
                        <li> <a href="/search">Модуль поиска</a></li>
                    </ul>
                </div>
                
                <div class="module">
                    <h3> Архитектура системы:</h3>
                    <ul>
                        <li> <strong>Презентационный слой:</strong> Flask Blueprints</li>
                        <li> <strong>Бизнес-логика:</strong> Сервисы</li>
                        <li> <strong>Слой данных:</strong> Модели SQLAlchemy</li>
                        <li> <strong>База данных:</strong> SQLite</li>
                    </ul>
                </div>
            </div>
        </body>
        </html>
        """
    except Exception as e:
        return f"""
        <!DOCTYPE html>
        <html>
        <head><title>Ошибка базы данных</title></head>
        <body style="margin: 40px;">
            <h2 style="color: red;"> Ошибка базы данных</h2>
            <p>База данных устарела и не соответствует модели.</p>
            <p><strong>Решение:</strong> <a href="/init-db">Пересоздать базу данных</a></p>
            <p><em>Техническая информация: {str(e)}</em></p>
        </body>
        </html>
        """

@app.route("/init-db")
def init_database():
    try:
        initialize_sample_data()
        return """
        <!DOCTYPE html>
        <html>
        <head><title>Инициализация</title></head>
        <body style="margin: 40px;">
            <h2 style="color: green;"> База данных успешно инициализирована!</h2>
            <p>Созданы тестовые данные:</p>
            <ul>
                <li>2 выпускника</li>
                <li>1 работодатель</li>
            </ul>
            <p>
                <a href="/"> На главную</a> | 
                <a href="/graduates"> Посмотреть выпускников</a> |
                <a href="/employers"> Посмотреть работодателей</a>
            </p>
        </body>
        </html>
        """
    except Exception as e:
        return f"""
        <!DOCTYPE html>
        <html>
        <head><title>Ошибка</title></head>
        <body style="margin: 40px;">
            <h2 style="color: red;"> Ошибка инициализации</h2>
            <p>{str(e)}</p>
            <p><a href="/"> На главную</a></p>
        </body>
        </html>
        """, 500

# ==================== РЕГИСТРАЦИЯ BLUEPRINTS ====================
app.register_blueprint(graduates_bp)
app.register_blueprint(employers_bp)
app.register_blueprint(search_bp)

print(" Blueprints зарегистрированы")

# ==================== ЗАПУСК СЕРВЕРА ====================
if __name__ == "__main__":
    # Принудительно пересоздаем базу данных при каждом запуске
    print(" Создание новой базы данных...")
    if os.path.exists("graduates.db"):
        os.remove("graduates.db")
    
    with app.app_context():
        db.create_all()
        initialize_sample_data()
    
    print("=" * 70)
    print("АИС 'Выпускники колледжа' - МОДУЛЬНАЯ АРХИТЕКТУРА")
    print("=" * 70)
    print("  Уровни архитектуры:")
    print("   •  Презентационный слой - 3 Blueprint'а")
    print("   •  Бизнес-логика - 2 сервиса") 
    print("   •  Слой данных - 2 модели SQLAlchemy")
    print("   •  База данных - SQLite")
    print("=" * 70)
    print(f" Сервер запущен: http://127.0.0.1:5000")
    print(" Модули:")
    print("   1. Главная страница: /")
    print("   2. Выпускники: /graduates")
    print("   3. Работодатели: /employers") 
    print("   4. Поиск: /search")
    print("=" * 70)
    
    app.run(host="127.0.0.1", port=5000, debug=True)