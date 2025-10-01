#!/usr/bin/env python
# -*- coding: utf-8 -*-

class Config:
    """Конфигурация приложения"""
    SQLALCHEMY_DATABASE_URI = "sqlite:///graduates.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    APPLICATION_HOST = "127.0.0.1"
    APPLICATION_PORT = 5000