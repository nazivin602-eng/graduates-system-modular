#!/usr/bin/env python
# -*- coding: utf-8 -*-

from flask import Blueprint, Response
from app.business.services.report_service import ReportService
from app.business.services.graduate_service import GraduateService

bp = Blueprint('reports', __name__)
report_service = ReportService()
graduate_service = GraduateService()

@bp.route("/reports")
def show_reports():
    """Отображение страницы отчетов"""
    stats = graduate_service.get_graduates_statistics()
    employment_report = report_service.generate_employment_report()
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head><title>Отчеты</title><meta charset="utf-8"></head>
    <body>
        <h2>Отчеты системы</h2>
        
        <h3>Статистика</h3>
        <p>{stats['message']}</p>
        <p>{employment_report['message']}</p>
        
        <h3>Доступные отчеты</h3>
        <ul>
            <li><a href="/report/graduates-csv">Экспорт выпускников в CSV</a></li>
            <li><a href="/report/employment">Отчет по трудоустройству</a></li>
        </ul>
        
        <p><a href="/">На главную</a></p>
    </body>
    </html>
    """
    
    return html_content

@bp.route("/report/graduates-csv")
def export_graduates_csv():
    """Экспорт выпускников в CSV"""
    csv_data = report_service.generate_graduates_csv()
    
    return Response(
        csv_data,
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=graduates.csv"}
    )

@bp.route("/report/employment")
def employment_report():
    """Отчет по трудоустройству"""
    report_data = report_service.generate_employment_report()
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head><title>Отчет по трудоустройству</title><meta charset="utf-8"></head>
    <body>
        <h2>Отчет по трудоустройству</h2>
        <p><strong>Всего выпускников:</strong> {report_data['total_graduates']}</p>
        <p><strong>Всего работодателей:</strong> {report_data['total_employers']}</p>
        <p><a href="/reports">Назад к отчетам</a> | <a href="/">На главную</a></p>
    </body>
    </html>
    """
    
    return html_content