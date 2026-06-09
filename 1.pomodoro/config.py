"""設定ファイル（開発/テスト/本番環境）"""
import os


class Config:
    """基本設定"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-key')
    SESSION_TYPE = 'filesystem'
    TESTING = False


class DevelopmentConfig(Config):
    """開発環境"""
    DEBUG = True
    DATABASE = 'pomodoro.db'


class TestingConfig(Config):
    """テスト環境"""
    DEBUG = True
    TESTING = True
    DATABASE = ':memory:'


class ProductionConfig(Config):
    """本番環境"""
    DEBUG = False
    DATABASE = os.getenv('DATABASE_URL', 'pomodoro.db')


config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
