#!/usr/bin/env python
# -*- coding: utf-8 -*-

from typing import List, Optional, TypeVar, Generic
from app import db

T = TypeVar('T', bound=db.Model)

class BaseRepository(Generic[T]):
    """Базовый репозиторий для работы с данными"""
    
    def __init__(self, model_class: T):
        self.model_class = model_class
    
    def find_by_id(self, id: int) -> Optional[T]:
        """Найти по ID"""
        return self.model_class.query.get(id)
    
    def find_all(self) -> List[T]:
        """Найти все записи"""
        return self.model_class.query.all()
    
    def save(self, entity: T) -> T:
        """Сохранить сущность"""
        db.session.add(entity)
        db.session.commit()
        return entity
    
    def delete(self, entity: T) -> None:
        """Удалить сущность"""
        db.session.delete(entity)
        db.session.commit()
    
    def count(self) -> int:
        """Получить количество записей"""
        return self.model_class.query.count()