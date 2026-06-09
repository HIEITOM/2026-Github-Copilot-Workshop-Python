"""Session モデルのユニットテスト"""
import pytest
from datetime import datetime, timedelta
from pomodoro.models.session import Session


@pytest.mark.unit
class TestSessionCreation:
    """セッション生成のテスト"""
    
    def test_session_creation_default(self):
        """デフォルト値でセッションが作成されることをテスト"""
        session = Session()
        
        assert session.id is None
        assert session.session_type == 'work'
        assert session.start_time is None
        assert session.end_time is None
        assert session.completed is False
    
    def test_session_creation_with_params(self):
        """パラメータ付きでセッションが作成されることをテスト"""
        session = Session(session_id=1, session_type='break')
        
        assert session.id == 1
        assert session.session_type == 'break'
        assert session.start_time is None
        assert session.end_time is None
        assert session.completed is False


@pytest.mark.unit
class TestSessionStart:
    """セッション開始のテスト"""
    
    def test_session_start(self):
        """セッションが開始されることをテスト"""
        session = Session()
        start_time = datetime(2026, 6, 9, 10, 0, 0)
        
        session.start(start_time)
        
        assert session.start_time == start_time
        assert session.end_time is None
        assert session.completed is False
    
    def test_session_is_active_when_started(self):
        """開始済みセッションがアクティブと判定されることをテスト"""
        session = Session()
        start_time = datetime(2026, 6, 9, 10, 0, 0)
        
        session.start(start_time)
        
        assert session.is_active() is True


@pytest.mark.unit
class TestSessionStop:
    """セッション終了のテスト"""
    
    def test_session_stop(self):
        """セッションが終了されることをテスト"""
        session = Session()
        start_time = datetime(2026, 6, 9, 10, 0, 0)
        end_time = datetime(2026, 6, 9, 10, 25, 0)
        
        session.start(start_time)
        session.stop(end_time)
        
        assert session.end_time == end_time
        assert session.completed is True
    
    def test_session_is_not_active_when_stopped(self):
        """終了したセッションがアクティブでないと判定されることをテスト"""
        session = Session()
        start_time = datetime(2026, 6, 9, 10, 0, 0)
        end_time = datetime(2026, 6, 9, 10, 25, 0)
        
        session.start(start_time)
        session.stop(end_time)
        
        assert session.is_active() is False


@pytest.mark.unit
class TestSessionDuration:
    """セッション期間計算のテスト"""
    
    def test_duration_25_minutes(self):
        """25分間のセッション期間を計算"""
        session = Session()
        start_time = datetime(2026, 6, 9, 10, 0, 0)
        end_time = datetime(2026, 6, 9, 10, 25, 0)
        
        session.start(start_time)
        session.stop(end_time)
        
        assert session.get_duration() == 1500  # 25分 = 1500秒
    
    def test_duration_5_minutes(self):
        """5分間のセッション期間を計算"""
        session = Session()
        start_time = datetime(2026, 6, 9, 10, 30, 0)
        end_time = datetime(2026, 6, 9, 10, 35, 0)
        
        session.start(start_time)
        session.stop(end_time)
        
        assert session.get_duration() == 300  # 5分 = 300秒
    
    def test_duration_1_second(self):
        """1秒間のセッション期間を計算"""
        session = Session()
        start_time = datetime(2026, 6, 9, 10, 0, 0)
        end_time = datetime(2026, 6, 9, 10, 0, 1)
        
        session.start(start_time)
        session.stop(end_time)
        
        assert session.get_duration() == 1
    
    def test_duration_not_started(self):
        """未開始セッションの期間は0"""
        session = Session()
        
        assert session.get_duration() == 0.0
    
    def test_duration_started_but_not_stopped(self):
        """開始済みで未終了セッションの期間は0"""
        session = Session()
        start_time = datetime(2026, 6, 9, 10, 0, 0)
        
        session.start(start_time)
        
        assert session.get_duration() == 0.0


@pytest.mark.unit
class TestSessionTypes:
    """セッションタイプのテスト"""
    
    def test_work_session_type(self):
        """作業セッションのタイプが設定されることをテスト"""
        session = Session(session_type='work')
        
        assert session.session_type == 'work'
    
    def test_break_session_type(self):
        """休憩セッションのタイプが設定されることをテスト"""
        session = Session(session_type='break')
        
        assert session.session_type == 'break'
    
    def test_session_type_change(self):
        """セッションタイプが変更できることをテスト"""
        session = Session(session_type='work')
        session.session_type = 'break'
        
        assert session.session_type == 'break'
