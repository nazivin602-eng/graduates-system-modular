#!/usr/bin/env python
# -*- coding: utf-8 -*-

from typing import Dict, Any
from io import StringIO
import csv
from app.data.repositories.graduate_repository import GraduateRepository
from app.data.repositories.employer_repository import EmployerRepository

class ReportService:
    """Сервис для генерации отчетов"""
    
    def __init__(self):
        self.graduate_repository = GraduateRepository()
        self.employer_repository = EmployerRepository()
    
    def generate_graduates_csv(self) -> str:
        """Сгенерировать CSV отчет по выпускникам"""
        graduates = self.graduate_repository.find_all()
        
        si = StringIO()
        writer = csv.writer(si)
        writer.writerow(["ID", "Фамилия", "Имя", "Отчество", "Email", "Телефон"])
        
        for graduate in graduates:
            writer.writerow([
                graduate.id,
                graduate.last_name,
                graduate.first_name,
                graduate.middle_name or "",
                graduate.email or "",
                graduate.phone or ""
            ])
        
        return si.getvalue()
    
    def generate_employment_report(self) -> Dict[str, Any]:
        """Сгенерировать отчет по трудоустройству"""
        total_graduates = self.graduate_repository.count()
        total_employers = self.employer_repository.count()
        
        return {
            "total_graduates": total_graduates,
            "total_employers": total_employers,
            "message": f"Статистика системы: {total_graduates} выпускников, {total_employers} работодателей"
        }