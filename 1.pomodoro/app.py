"""ポモドーロタイマー Web アプリケーションのメインエントリポイント"""
from flask import Flask, render_template
from config import config
import os


def create_app(config_name='development'):
    """Flask アプリケーションファクトリ"""
    app = Flask(__name__)
    
    # 環境に応じた設定を読み込み
    env = os.getenv('FLASK_ENV', 'development')
    app.config.from_object(config.get(env, config['development']))
    
    # ルートエンドポイント
    @app.route('/')
    def index():
        """メインページを表示"""
        return render_template('index.html')
    
    @app.route('/api/health')
    def health():
        """ヘルスチェック用エンドポイント"""
        return {'status': 'ok', 'message': 'Pomodoro Timer API is running'}
    
    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
