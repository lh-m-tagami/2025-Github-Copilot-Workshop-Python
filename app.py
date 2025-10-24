"""
ポモドーロタイマー Flaskアプリケーション
アプリケーションファクトリーパターンを使用
"""
from flask import Flask
import os
from config import config


def create_app(config_name=None):
    """
    Flaskアプリケーションを作成するファクトリー関数
    
    Args:
        config_name (str): 使用する設定名 ('development', 'testing', 'production')
    
    Returns:
        Flask: 設定済みのFlaskアプリケーション
    """
    app = Flask(__name__)
    
    # 設定の読み込み
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'default')
    
    app.config.from_object(config[config_name])
    
    # Blueprintの登録（後で実装）
    register_blueprints(app)
    
    # エラーハンドラーの登録
    register_error_handlers(app)
    
    return app


def register_blueprints(app):
    """
    Blueprintを登録する
    
    Args:
        app (Flask): Flaskアプリケーション
    """
    # メインページのルート
    from routes import main_bp
    app.register_blueprint(main_bp)
    
    # APIルート（後で実装）
    # from routes.api import api_bp
    # app.register_blueprint(api_bp, url_prefix='/api')


def register_error_handlers(app):
    """
    エラーハンドラーを登録する
    
    Args:
        app (Flask): Flaskアプリケーション
    """
    @app.errorhandler(404)
    def not_found_error(error):
        return {'error': 'Not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return {'error': 'Internal server error'}, 500


# 開発サーバー用のアプリケーションインスタンス作成
if __name__ == '__main__':
    app = create_app('development')
    app.run(debug=True, host='0.0.0.0', port=5000)
