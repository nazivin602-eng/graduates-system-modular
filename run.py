#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
import os

# Добавляем текущую директорию в путь для импортов
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.business.models.graduate import GraduateModel
from app.business.models.employer import EmployerModel

app = create_app()

def initialize_sample_data():
    """Инициализация тестовых данных"""
    with app.app_context():
        db.drop_all()
        db.create_all()
        
        employer = EmployerModel(
            name="OOO Alpha Technologies",
            industry="IT",
            contact_person="Иван Иванов",
            contact_phone="+7-900-000-00-01",
            email="hr@alpha.ru"
        )
        db.session.add(employer)
        
        grad1 = GraduateModel(
            last_name="Иванов",
            first_name="Петр",
            middle_name="Сергеевич",
            email="ivanov@example.com"
        )
        
        grad2 = GraduateModel(
            last_name="Петрова", 
            first_name="Мария",
            middle_name="Ивановна",
            email="petrova@example.com"
        )
        
        db.session.add(grad1)
        db.session.add(grad2)
        db.session.commit()
        print("✅ База данных инициализирована")

# Простые маршруты
@app.route("/")
def main_page():
    return """
    <!DOCTYPE html>
    <html>
    <head><title>АИС Выпускники</title><meta charset="utf-8"></head>
    <body>
        <h1>АИС Выпускники колледжа</h1>
        <p><strong>Модульная архитектура</strong></p>
        <ul>
            <li><a href="/init">Инициализировать БД</a></li>
            <li><a href="/graduates">Выпускники</a></li>
            <li><a href="/employers">Работодатели</a></li>
        </ul>
    </body>
    </html>
    """

@app.route("/init")
def init_db():
    try:
        initialize_sample_data()
        return "<h2>✅ База данных инициализирована!</h2><a href='/'>На главную</a>"
    except Exception as e:
        return f"<h2>❌ Ошибка: {str(e)}</h2>"

@app.route("/graduates")
def show_graduates():
    with app.app_context():
        graduates = GraduateModel.query.all()
    
    html = "<h2>Выпускники</h2>"
    if graduates:
        html += "<ul>"
        for g in graduates:
            html += f"<li>{g.get_full_name()} - {g.email}</li>"
        html += "</ul>"
    else:
        html += "<p>Нет выпускников</p>"
    
    html += "<a href='/'>На главную</a>"
    return html

@app.route("/employers")
def show_employers():
    with app.app_context():
        employers = EmployerModel.query.all()
    
    html = "<h2>Работодатели</h2>"
    if employers:
        html += "<ul>"
        for e in employers:
            html += f"<li>{e.name} - {e.industry}</li>"
        html += "</ul>"
    else:
        html += "<p>Нет работодателей</p>"
    
    html += "<a href='/'>На главную</a>"
    return html

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    
    print("=" * 50)
    print("🎓 АИС Выпускники - Модульная структура")
    print("🌐 http://127.0.0.1:5000")
    print("=" * 50)
    
    app.run(host="127.0.0.1", port=5000, debug=True)