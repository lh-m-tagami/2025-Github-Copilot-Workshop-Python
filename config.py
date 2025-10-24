"""
ポモドーロタイマー アプリケーション設定
"""
import os
from datetime import timedelta


class Config:
    """基本設定クラス"""
    
    # Flask設定
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # ポモドーロタイマー設定
    WORK_DURATION = 25 * 60  # 25分（秒単位）
    BREAK_DURATION = 5 * 60  # 5分（秒単位）
    LONG_BREAK_DURATION = 15 * 60  # 15分（秒単位）
    SESSIONS_UNTIL_LONG_BREAK = 4  # 長休憩までのセッション数
    
    # データベース設定
    DATABASE_URL = os.environ.get('DATABASE_URL') or 'sqlite:///pomodoro.db'
    
    # アプリケーション設定
    TIMEZONE = 'Asia/Tokyo'
    
    # 開発用設定
    DEBUG = False
    TESTING = False


class DevelopmentConfig(Config):
    """開発環境設定"""
    DEBUG = True
    DATABASE_URL = 'sqlite:///pomodoro_dev.db'


class TestingConfig(Config):
    """テスト環境設定"""
    TESTING = True
    DATABASE_URL = ':memory:'  # インメモリデータベース
    SECRET_KEY = 'test-secret-key'
    
    # テスト用の短いタイマー設定
    WORK_DURATION = 10  # 10秒
    BREAK_DURATION = 5   # 5秒


class ProductionConfig(Config):
    """本番環境設定"""
    SECRET_KEY = os.environ.get('SECRET_KEY')
    DATABASE_URL = os.environ.get('DATABASE_URL')
    
    def __init__(self):
        if not self.SECRET_KEY:
            raise ValueError("SECRET_KEY environment variable must be set in production")


# 設定の選択
config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}