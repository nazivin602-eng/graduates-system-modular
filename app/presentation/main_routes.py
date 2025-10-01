#!/usr/bin/env python
# -*- coding: utf-8 -*-

from app import db
from app.business.models.graduate import GraduateModel
from app.business.models.employer import EmployerModel

def initialize_sample_data():
    """Инициализация тестовых данных"""
    # Очистка базы
    db.drop_all()
    db.create_all()
    
    # Добавление тестового работодателя
    sample_employer = EmployerModel(
        name="OOO Alpha Technologies",
        industry="Информационные технологии",
        contact_person="Иван Иванов",
        contact_phone="+7-900-000-00-01",
        email="hr@alpha-tech.ru"
    )
    db.session.add(sample_employer)
    
    # Добавление тестовых выпускников
    graduate1 = GraduateModel(
        last_name="Иванов",
        first_name="Петр",
        middle_name="Сергеевич",
        email="ivanov@example.com",
        phone="+7-900-111-11-11"
    )
    
    graduate2 = GraduateModel(
        last_name="Петрова",
        first_name="Мария",
        middle_name="Ивановна", 
        email="petrova@example.com",
        phone="+7-900-222-22-22"
    )
    
    db.session.add(graduate1)
    db.session.add(graduate2)
    db.session.commit()
    
    print("✅ База данных инициализирована с тестовыми данными")

def main_page():
    """Главная страница системы"""
    html_template = """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>АИС Выпускники колледжа</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            h1 { color: #2c3e50; }
            ul { list-style-type: none; padding: 0; }
            li { margin: 10px 0; }
            a { text-decoration: none; color: #3498db; }
            a:hover { text-decoration: underline; }
            .container { max-width: 800px; margin: 0 auto; }
            .module { background: #f8f9fa; padding: 20px; margin: 10px 0; border-radius: 5px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎓 АИС Выпускники колледжа</h1>
            <p><strong>Модульная архитектура</strong> - полная версия</p>
            
            <div class="module">
                <h2>📊 Основные модули системы:</h2>
                <ul>
                    <li>📁 <a href="/initialize-database">Инициализировать базу данных</a> 
                        <br><small>(создает тестовые данные)</small></li>
                    <li>👥 <a href="/graduates">Модуль выпускников</a></li>
                    <li>🏢 <a href="/employers">Модуль работодателей</a></li>
                    <li>🔍 <a href="/search">Модуль поиска</a></li>
                    <li>📈 <a href="/reports">Модуль отчетности</a></li>
                </ul>
            </div>
            
            <div class="module">
                <h3>🏗️ Архитектура системы:</h3>
                <ul>
                    <li><strong>Презентационный слой:</strong> Маршруты Flask</li>
                    <li><strong>Бизнес-логика:</strong> Сервисы и валидация</li>
                    <li><strong>Слой данных:</strong> Репозитории и модели</li>
                    <li><strong>База данных:</strong> SQLite с SQLAlchemy</li>
                </ul>
            </div>
            
            <hr>
            <footer>
                <small>Система управления выпускниками 2025 | Модульная архитектура</small>
            </footer>
        </div>
    </body>
    </html>
    """
    return html_template

def initialize_database():
    """Инициализация базы данных"""
    try:
        initialize_sample_data()
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Инициализация БД</title>
            <meta charset="utf-8">
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; }
                .success { color: #27ae60; padding: 20px; background: #d5f4e6; border-radius: 5px; }
            </style>
        </head>
        <body>
            <div class="success">
                <h2>✅ База данных успешно инициализирована!</h2>
                <p>Созданы тестовые данные:</p>
                <ul>
                    <li>2 выпускника</li>
                    <li>1 работодатель</li>
                </ul>
            </div>
            <p><a href="/">Вернуться на главную</a></p>
        </body>
        </html>
        """
    except Exception as error:
        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Ошибка</title>
            <meta charset="utf-8">
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; }
                .error { color: #c0392b; padding: 20px; background: #fadbd8; border-radius: 5px; }
            </style>
        </head>
        <body>
            <div class="error">
                <h2>❌ Ошибка инициализации базы данных</h2>
                <p>{str(error)}</p>
            </div>
            <p><a href="/">Вернуться на главную</a></p>
        </body>
        </html>
        """, 500