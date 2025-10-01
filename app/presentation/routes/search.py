#!/usr/bin/env python
# -*- coding: utf-8 -*-

from flask import Blueprint, request, render_template_string
from app.business.services.graduate_service import GraduateService

bp = Blueprint('search', __name__)
graduate_service = GraduateService()

@bp.route("/search", methods=["GET", "POST"])
def search_graduates():
    """Поиск выпускников"""
    results = []
    query = ""
    
    if request.method == "POST":
        query = request.form.get("q", "").strip()
        if query:
            results = graduate_service.search_graduates(query)
    
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Поиск выпускников</title>
        <meta charset="utf-8">
    </head>
    <body>
        <h2>Поиск выпускников</h2>
        <form method="post">
            Поиск (ФИО / email / телефон): 
            <input name="q" value="{{ query }}" style="padding: 8px; width: 300px;">
            <button type="submit" style="padding: 8px 16px;">Найти</button>
        </form>
        <h3>Результаты поиска</h3>
    """
    
    if results:
        html_content += "<ul>"
        for graduate in results:
            email_display = graduate.email or "нет email"
            html_content += f"""
                <li style="margin: 10px 0;">
                    <strong>{graduate.get_full_name()}</strong> — {email_display}
                    <small>(ID: {graduate.id})</small>
                </li>
            """
        html_content += "</ul>"
    else:
        if query:
            html_content += "<p>Ничего не найдено</p>"
        else:
            html_content += "<p>Введите поисковый запрос</p>"
    
    html_content += """
        <p><a href="/">На главную</a></p>
    </body>
    </html>
    """
    
    return render_template_string(html_content, results=results, query=query)