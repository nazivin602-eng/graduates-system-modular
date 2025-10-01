#!/usr/bin/env python
# -*- coding: utf-8 -*-

from typing import List
from app.data.repositories.base_repository import BaseRepository
from app.business.models.employer import EmployerModel

class EmployerRepository(BaseRepository[EmployerModel]):
    """Репозиторий для работы с работодателями"""
    
    def __init__(self):
        super().__init__(EmployerModel)