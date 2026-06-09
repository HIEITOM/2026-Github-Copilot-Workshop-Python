"""pytest設定ファイル - フィクスチャと環境設定"""
import pytest
import sys
import os
from pathlib import Path
from datetime import datetime

# プロジェクトルートをパスに追加
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# テスト環境の設定
os.environ['FLASK_ENV'] = 'testing'


@pytest.fixture
def temp_db(tmp_path):
    """テスト用一時データベースパス"""
    db_path = tmp_path / "test.db"
    yield str(db_path)
    # テスト後、DBファイルは自動削除


@pytest.fixture(autouse=True)
def reset_env(monkeypatch):
    """各テスト前に環境をリセット"""
    monkeypatch.setenv('FLASK_ENV', 'testing')


@pytest.fixture
def mock_datetime(monkeypatch):
    """日時をモック化するフィクスチャ"""
    fixed_time = datetime(2026, 6, 9, 10, 0, 0)
    
    class MockDatetime:
        def __init__(self):
            self.current_time = fixed_time
        
        def now(self):
            return self.current_time
        
        def set_time(self, dt):
            self.current_time = dt
    
    mock_dt = MockDatetime()
    return mock_dt


@pytest.fixture
def flask_app():
    """Flask テスト用アプリケーション"""
    from app import create_app
    
    app = create_app('testing')
    app.config['TESTING'] = True
    
    return app


@pytest.fixture
def flask_client(flask_app):
    """Flask テスト用クライアント"""
    return flask_app.test_client()


@pytest.fixture
def app_context(flask_app):
    """Flask アプリケーションコンテキスト"""
    with flask_app.app_context():
        yield flask_app
