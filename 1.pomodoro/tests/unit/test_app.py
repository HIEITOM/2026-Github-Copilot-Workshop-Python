"""Flask アプリケーションのユニットテスト"""
import pytest
import os
from app import create_app
from config import config


@pytest.mark.unit
class TestCreateApp:
    """Flask アプリケーションファクトリのテスト"""
    
    def test_create_app_default_config(self):
        """デフォルト設定でアプリが作成されることをテスト"""
        app = create_app()
        
        assert app is not None
        assert app.config is not None
    
    def test_create_app_development_config(self):
        """開発環境設定でアプリが作成されることをテスト"""
        os.environ['FLASK_ENV'] = 'development'
        app = create_app('development')
        
        assert app.config['DEBUG'] is True
        assert app.config['TESTING'] is False
    
    def test_create_app_testing_config(self):
        """テスト環境設定でアプリが作成されることをテスト"""
        app = create_app('testing')
        
        assert app.config['DEBUG'] is True
        assert app.config['TESTING'] is True
        assert app.config['DATABASE'] == ':memory:'
    
    def test_create_app_production_config(self):
        """本番環境設定でアプリが作成されることをテスト"""
        app = create_app('production')
        
        assert app.config['DEBUG'] is False
        assert app.config['TESTING'] is False


@pytest.mark.unit
class TestIndexRoute:
    """/ エンドポイントのテスト"""
    
    @pytest.fixture
    def client(self):
        """テスト用 Flask クライアント"""
        app = create_app('testing')
        app.config['TESTING'] = True
        
        with app.test_client() as client:
            yield client
    
    def test_index_route_returns_200(self, client):
        """/ エンドポイントが200を返すことをテスト"""
        response = client.get('/')
        
        assert response.status_code == 200
    
    def test_index_route_returns_html(self, client):
        """/ エンドポイントが HTML を返すことをテスト"""
        response = client.get('/')
        
        assert response.content_type == 'text/html; charset=utf-8'
    
    def test_index_route_contains_content(self, client):
        """/ エンドポイントが content を含むことをテスト"""
        response = client.get('/')
        
        # HTML レスポンスが空でないことを確認
        assert len(response.data) > 0


@pytest.mark.unit
class TestHealthRoute:
    """/api/health エンドポイントのテスト"""
    
    @pytest.fixture
    def client(self):
        """テスト用 Flask クライアント"""
        app = create_app('testing')
        app.config['TESTING'] = True
        
        with app.test_client() as client:
            yield client
    
    def test_health_route_returns_200(self, client):
        """/api/health エンドポイントが200を返すことをテスト"""
        response = client.get('/api/health')
        
        assert response.status_code == 200
    
    def test_health_route_returns_json(self, client):
        """/api/health エンドポイントが JSON を返すことをテスト"""
        response = client.get('/api/health')
        
        assert response.content_type == 'application/json'
    
    def test_health_route_response_structure(self, client):
        """/api/health レスポンスの構造をテスト"""
        response = client.get('/api/health')
        data = response.get_json()
        
        assert 'status' in data
        assert 'message' in data
    
    def test_health_route_status_ok(self, client):
        """/api/health レスポンスのステータスが 'ok' であることをテスト"""
        response = client.get('/api/health')
        data = response.get_json()
        
        assert data['status'] == 'ok'
    
    def test_health_route_message(self, client):
        """/api/health レスポンスのメッセージをテスト"""
        response = client.get('/api/health')
        data = response.get_json()
        
        assert 'Pomodoro Timer API' in data['message']


@pytest.mark.unit
class TestAppRoutes:
    """アプリケーションルートの統合テスト"""
    
    @pytest.fixture
    def client(self):
        """テスト用 Flask クライアント"""
        app = create_app('testing')
        app.config['TESTING'] = True
        
        with app.test_client() as client:
            yield client
    
    def test_404_route_not_found(self, client):
        """存在しないエンドポイントが404を返すことをテスト"""
        response = client.get('/nonexistent')
        
        assert response.status_code == 404
    
    def test_multiple_requests_succeed(self, client):
        """複数のリクエストが成功することをテスト"""
        # 複数回リクエスト
        for _ in range(3):
            response = client.get('/api/health')
            assert response.status_code == 200
