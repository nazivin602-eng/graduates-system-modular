#!/usr/bin/env python
# -*- coding: utf-8 -*-

from typing import Dict, Any

class GraduateValidator:
    """Валидатор данных выпускников"""
    
    @staticmethod
    def validate_graduate_data(data: Dict[str, Any]) -> Dict[str, Any]:
        """Валидация данных выпускника"""
        errors = []
        
        # Проверка обязательных полей
        if not data.get("last_name") or not data.get("last_name").strip():
            errors.append("Фамилия является обязательным полем")
        
        if not data.get("first_name") or not data.get("first_name").strip():
            errors.append("Имя является обязательным полем")
        
        # Проверка email (если указан)
        email = data.get("email")
        if email and "@" not in email:
            errors.append("Email должен содержать символ @")
        
        return {
            "success": len(errors) == 0,
            "message": "; ".join(errors) if errors else "Данные валидны",
            "errors": errors
        }