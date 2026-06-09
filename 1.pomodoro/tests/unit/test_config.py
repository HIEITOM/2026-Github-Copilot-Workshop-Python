"""設定ファイルのユニットテスト"""
import pytest
import os
from config import Config, DevelopmentConfig, TestingConfig, ProductionConfig, config


@pytest.mark.unit
class TestBaseConfig:
    """基本設定（Config）のテスト"""
    
    def test_base_config_secret_key_default(self):
        """デフォルトのシークレットキーが設定されることをテスト"""
        # 環境変数をクリア
        os.environ.pop('SECRET_KEY', None)
        
        cfg = Config()
        assert cfg.SECRET_KEY == 'dev-key'
    
    def test_base_config_secret_key_from_env(self):
        """環境変数からシークレットキーが読み込まれることをテスト"""
        test_key = 'test-secret-key'
        os.environ['SECRET_KEY'] = test_key
        
        cfg = Config()
        assert cfg.SECRET_KEY == test_key
        
        # クリーンアップ
        os.environ.pop('SECRET_KEY', None)
    
    def test_base_config_session_type(self):
        """セッションタイプが設定されることをテスト"""
        cfg = Config()
        assert cfg.SESSION_TYPE == 'filesystem'
    
    def test_base_config_testing_flag(self):
        """TESTING フラグがデフォルトで False であることをテスト"""
        cfg = Config()
        assert cfg.TESTING is False


@pytest.mark.unit
class TestDevelopmentConfig:
    """開発環境設定のテスト"""
    
    def test_development_config_debug_enabled(self):
        """デバッグが有効であることをテスト"""
        cfg = DevelopmentConfig()
        assert cfg.DEBUG is True
    
    def test_development_config_testing_disabled(self):
        """TESTING が False であることをテスト"""
        cfg = DevelopmentConfig()
        assert cfg.TESTING is False
    
    def test_development_config_database(self):
        """データベースパスが正しく設定されることをテスト"""
        cfg = DevelopmentConfig()
        assert cfg.DATABASE == 'pomodoro.db'
    
    def test_development_config_inherits_base(self):
        """基本設定を継承していることをテスト"""
        cfg = DevelopmentConfig()
        assert cfg.SESSION_TYPE == 'filesystem'


@pytest.mark.unit
class TestTestingConfig:
    """テスト環境設定のテスト"""
    
    def test_testing_config_debug_enabled(self):
        """デバッグが有効であることをテスト"""
        cfg = TestingConfig()
        assert cfg.DEBUG is True
    
    def test_testing_config_testing_enabled(self):
        """TESTING が True であることをテスト"""
        cfg = TestingConfig()
        assert cfg.TESTING is True
    
    def test_testing_config_database_in_memory(self):
        """データベースがメモリ内DBであることをテスト"""
        cfg = TestingConfig()
        assert cfg.DATABASE == ':memory:'
    
    def test_testing_config_inherits_base(self):
        """基本設定を継承していることをテスト"""
        cfg = TestingConfig()
        assert cfg.SESSION_TYPE == 'filesystem'


@pytest.mark.unit
class TestProductionConfig:
    """本番環境設定のテスト"""
    
    def test_production_config_debug_disabled(self):
        """デバッグが無効であることをテスト"""
        cfg = ProductionConfig()
        assert cfg.DEBUG is False
    
    def test_production_config_testing_disabled(self):
        """TESTING が False であることをテスト"""
        cfg = ProductionConfig()
        assert cfg.TESTING is False
    
    def test_production_config_database_default(self):
        """データベースパスがデフォルト値であることをテスト"""
        os.environ.pop('DATABASE_URL', None)
        cfg = ProductionConfig()
        assert cfg.DATABASE == 'pomodoro.db'
    
    def test_production_config_database_from_env(self):
        """環境変数からデータベースパスが読み込まれることをテスト"""
        test_db = 'postgresql://user:pass@localhost/dbname'
        os.environ['DATABASE_URL'] = test_db
        
        cfg = ProductionConfig()
        assert cfg.DATABASE == test_db
        
        # クリーンアップ
        os.environ.pop('DATABASE_URL', None)
    
    def test_production_config_inherits_base(self):
        """基本設定を継承していることをテスト"""
        cfg = ProductionConfig()
        assert cfg.SESSION_TYPE == 'filesystem'


@pytest.mark.unit
class TestConfigDict:
    """設定辞書のテスト"""
    
    def test_config_dict_contains_development(self):
        """開発環境設定が含まれることをテスト"""
        assert 'development' in config
        assert config['development'] == DevelopmentConfig
    
    def test_config_dict_contains_testing(self):
        """テスト環境設定が含まれることをテスト"""
        assert 'testing' in config
        assert config['testing'] == TestingConfig
    
    def test_config_dict_contains_production(self):
        """本番環境設定が含まれることをテスト"""
        assert 'production' in config
        assert config['production'] == ProductionConfig
    
    def test_config_dict_contains_default(self):
        """デフォルト設定が含まれることをテスト"""
        assert 'default' in config
        # デフォルトは開発環境
        assert config['default'] == DevelopmentConfig
    
    def test_config_dict_returns_config_class(self):
        """設定辞書が Config クラスを返すことをテスト"""
        development_cfg = config['development']
        assert issubclass(development_cfg, Config)
    
    def test_all_config_classes_inherit_from_base(self):
        """すべての設定クラスが基本設定を継承していることをテスト"""
        assert issubclass(DevelopmentConfig, Config)
        assert issubclass(TestingConfig, Config)
        assert issubclass(ProductionConfig, Config)


@pytest.mark.unit
class TestConfigIntegration:
    """設定の統合テスト"""
    
    def test_each_config_has_required_attributes(self):
        """すべての設定が必須属性を持つことをテスト"""
        configs_to_test = [
            ('development', DevelopmentConfig),
            ('testing', TestingConfig),
            ('production', ProductionConfig),
        ]
        
        required_attrs = ['SECRET_KEY', 'SESSION_TYPE', 'TESTING', 'DATABASE']
        
        for name, cfg_class in configs_to_test:
            cfg = cfg_class()
            for attr in required_attrs:
                assert hasattr(cfg, attr), f"{name} config is missing {attr}"
    
    def test_config_instantiation(self):
        """すべての設定がインスタンス化できることをテスト"""
        for cfg_name, cfg_class in config.items():
            try:
                cfg = cfg_class()
                assert cfg is not None
            except Exception as e:
                pytest.fail(f"Failed to instantiate {cfg_name}: {str(e)}")
