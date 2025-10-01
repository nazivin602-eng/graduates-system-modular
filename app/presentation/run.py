#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.business.models.graduate import GraduateModel
from app.business.models.employer import EmployerModel
from app.business.services.graduate_service import GraduateService
from app.business.services.employer_service import EmployerService
from app.presentation.routes.graduates import create_graduates_blueprint
from app.presentation.routes.employers import create_employers_blueprint

app = create_app()

# Инициализация сервисов
with app.app_context():
    graduate_service = GraduateService(db)
    employer_service = EmployerService(db)

# Регистрация blueprint'ов
graduates_bp = create_graduates_blueprint(db, graduate_service)
employers_bp = create_employers_blueprint(employer_service)
app.register_blueprint(graduates_bp)
app.register_blueprint(employers_bp)

def initialize_sample_data():
    """Инициализация тестовых данных"""
    with app.app_context():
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
        
        print("✅ База данных инициализирована с тестовыми данными")

@app.route("/")
def main_page():
    return """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>АИС Выпускники</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            h1 { color: #2c3e50; }
            ul { list-style: none; padding: 0; }
            li { margin: 15px 0; }
            a { text-decoration: none; color: #3498db; font-size: 18px; }
            a:hover { color: #2980b9; }
            .container { max-width: 800px; margin: 0 auto; }
            .module { background: #f8f9fa; padding: 25px; margin: 20px 0; border-radius: 10px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎓 АИС Выпускники колледжа</h1>
            <p><strong>Полная модульная архитектура</strong></p>
            
            <div class="module">
                <h2>🚀 Быстрый старт:</h2>
                <ul>
                    <li>📁 <a href="/init-db">Инициализировать базу данных</a></li>
                </ul>
            </div>
            
            <div class="module">
                <h2>📊 Основные модули:</h2>
                <ul>
                    <li>👥 <a href="/graduates">Модуль выпускников</a></li>
                    <li>🏢 <a href="/employers">Модуль работодателей</a></li>
                </ul>
            </div>
            
            <div class="module">
                <h3>🏗️ Архитектура системы:</h3>
                <ul>
                    <li>✅ <strong>Презентационный слой:</strong> Flask Blueprints</li>
                    <li>✅ <strong>Бизнес-логика:</strong> Сервисы</li>
                    <li>✅ <strong>Слой данных:</strong> Модели и репозитории</li>
                    <li>✅ <strong>База данных:</strong> SQLAlchemy ORM</li>
                </ul>
            </div>
        </div>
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
        <body>
            <h2 style="color: green;">✅ База данных успешно инициализирована!</h2>
            <p>Созданы тестовые данные:</p>
            <ul>
                <li>2 выпускника</li>
                <li>1 работодатель</li>
            </ul>
            <p><a href="/">🏠 На главную</a> | <a href="/graduates">👥 Посмотреть выпускников</a></p>
        </body>
        </html>
        """
    except Exception as e:
        return f"""
        <!DOCTYPE html>
        <html>
        <head><title>Ошибка</title></head>
        <body>
            <h2 style="color: red;">❌ Ошибка инициализации</h2>
            <p>{str(e)}</p>
            <p><a href="/">🏠 На главную</a></p>
        </body>
        </html>
        """, 500

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    
    print("=" * 60)
    print("🎓 АИС 'Выпускники колледжа' - ПОЛНАЯ МОДУЛЬНАЯ АРХИТЕКТУРА")
    print("=" * 60)
    print("🏗️  Уровни архитектуры:")
    print("   • ✅ Презентационный слой - Flask Blueprints")
    print("   • ✅ Бизнес-логика - Сервисы") 
    print("   • ✅ Слой данных - Модели и репозитории")
    print("   • ✅ База данных - SQLAlchemy ORM")
    print("=" * 60)
    print(f"🌐 Сервер запущен: http://127.0.0.1:5000")
    print("📋 Модули:")
    print("   1. Инициализация БД: /init-db")
    print("   2. Выпускники: /graduates")
    print("   3. Работодатели: /employers")
    print("=" * 60)
    
    app.run(host="127.0.0.1", port=5000, debug=True)