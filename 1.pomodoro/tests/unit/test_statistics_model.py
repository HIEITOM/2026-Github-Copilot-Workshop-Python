"""Statistics モデルのユニットテスト"""
import pytest
from datetime import datetime
from pomodoro.models.session import Session
from pomodoro.models.statistics import Statistics


@pytest.mark.unit
class TestStatisticsCreation:
    """Statistics モデル生成のテスト"""
    
    def test_statistics_creation(self):
        """Statistics オブジェクトが初期化されることをテスト"""
        stats = Statistics()
        
        assert stats.completed_sessions == 0
        assert stats.total_seconds == 0
        assert stats.sessions == []
        assert stats.date is None


@pytest.mark.unit
class TestAddSession:
    """セッション追加のテスト"""
    
    def test_add_single_completed_session(self):
        """1つの完了したセッションを追加"""
        stats = Statistics()
        session = Session()
        session.start(datetime(2026, 6, 9, 10, 0, 0))
        session.stop(datetime(2026, 6, 9, 10, 25, 0))
        
        stats.add_session(session)
        
        assert stats.completed_sessions == 1
        assert stats.total_seconds == 1500
        assert len(stats.sessions) == 1
    
    def test_add_multiple_sessions(self):
        """複数のセッションを追加"""
        stats = Statistics()
        
        # セッション1: 25分
        session1 = Session()
        session1.start(datetime(2026, 6, 9, 10, 0, 0))
        session1.stop(datetime(2026, 6, 9, 10, 25, 0))
        stats.add_session(session1)
        
        # セッション2: 5分
        session2 = Session()
        session2.start(datetime(2026, 6, 9, 10, 30, 0))
        session2.stop(datetime(2026, 6, 9, 10, 35, 0))
        stats.add_session(session2)
        
        assert stats.completed_sessions == 2
        assert stats.total_seconds == 1800  # 25分 + 5分
        assert len(stats.sessions) == 2
    
    def test_add_uncompleted_session(self):
        """未完了のセッションを追加（追加されないことをテスト）"""
        stats = Statistics()
        session = Session()
        session.start(datetime(2026, 6, 9, 10, 0, 0))
        # stop() は呼ばない
        
        stats.add_session(session)
        
        assert stats.completed_sessions == 0
        assert stats.total_seconds == 0
        assert len(stats.sessions) == 0


@pytest.mark.unit
class TestGetTotalMinutes:
    """累積作業時間（分）の計算テスト"""
    
    def test_get_total_minutes_25_minutes(self):
        """25分の計算"""
        stats = Statistics()
        session = Session()
        session.start(datetime(2026, 6, 9, 10, 0, 0))
        session.stop(datetime(2026, 6, 9, 10, 25, 0))
        stats.add_session(session)
        
        assert stats.get_total_minutes() == 25
    
    def test_get_total_minutes_multiple_sessions(self):
        """複数セッションの合計"""
        stats = Statistics()
        
        session1 = Session()
        session1.start(datetime(2026, 6, 9, 10, 0, 0))
        session1.stop(datetime(2026, 6, 9, 10, 25, 0))
        stats.add_session(session1)
        
        session2 = Session()
        session2.start(datetime(2026, 6, 9, 10, 30, 0))
        session2.stop(datetime(2026, 6, 9, 10, 35, 0))
        stats.add_session(session2)
        
        assert stats.get_total_minutes() == 30  # 25分 + 5分
    
    def test_get_total_minutes_no_sessions(self):
        """セッションなしの場合"""
        stats = Statistics()
        
        assert stats.get_total_minutes() == 0


@pytest.mark.unit
class TestGetAverageSessionTime:
    """平均セッション時間（秒）のテスト"""
    
    def test_get_average_session_time_single_session(self):
        """1つのセッション"""
        stats = Statistics()
        session = Session()
        session.start(datetime(2026, 6, 9, 10, 0, 0))
        session.stop(datetime(2026, 6, 9, 10, 25, 0))
        stats.add_session(session)
        
        assert stats.get_average_session_time() == 1500
    
    def test_get_average_session_time_multiple_sessions(self):
        """複数セッションの平均"""
        stats = Statistics()
        
        # セッション1: 25分 (1500秒)
        session1 = Session()
        session1.start(datetime(2026, 6, 9, 10, 0, 0))
        session1.stop(datetime(2026, 6, 9, 10, 25, 0))
        stats.add_session(session1)
        
        # セッション2: 5分 (300秒)
        session2 = Session()
        session2.start(datetime(2026, 6, 9, 10, 30, 0))
        session2.stop(datetime(2026, 6, 9, 10, 35, 0))
        stats.add_session(session2)
        
        # 平均: (1500 + 300) / 2 = 900秒
        assert stats.get_average_session_time() == 900
    
    def test_get_average_session_time_no_sessions(self):
        """セッションなしの場合"""
        stats = Statistics()
        
        assert stats.get_average_session_time() == 0.0


@pytest.mark.unit
class TestGetCurrentStreak:
    """連続完了セッション数のテスト"""
    
    def test_get_current_streak_single_session(self):
        """1つの完了したセッション"""
        stats = Statistics()
        session = Session()
        session.start(datetime(2026, 6, 9, 10, 0, 0))
        session.stop(datetime(2026, 6, 9, 10, 25, 0))
        stats.add_session(session)
        
        assert stats.get_current_streak() == 1
    
    def test_get_current_streak_multiple_sessions(self):
        """複数の完了したセッション"""
        stats = Statistics()
        
        for i in range(3):
            session = Session()
            session.start(datetime(2026, 6, 9, 10 + i, 0, 0))
            session.stop(datetime(2026, 6, 9, 10 + i, 25, 0))
            stats.add_session(session)
        
        assert stats.get_current_streak() == 3
    
    def test_get_current_streak_no_sessions(self):
        """セッションなしの場合"""
        stats = Statistics()
        
        assert stats.get_current_streak() == 0


@pytest.mark.unit
class TestToDict:
    """to_dict メソッドのテスト"""
    
    def test_to_dict_structure(self):
        """辞書形式の構造をテスト"""
        stats = Statistics()
        session = Session()
        session.start(datetime(2026, 6, 9, 10, 0, 0))
        session.stop(datetime(2026, 6, 9, 10, 25, 0))
        stats.add_session(session)
        
        result = stats.to_dict()
        
        assert 'completed_sessions' in result
        assert 'total_minutes' in result
        assert 'average_session_time' in result
        assert 'current_streak' in result
        assert 'session_count' in result
    
    def test_to_dict_values(self):
        """辞書の値をテスト"""
        stats = Statistics()
        session = Session()
        session.start(datetime(2026, 6, 9, 10, 0, 0))
        session.stop(datetime(2026, 6, 9, 10, 25, 0))
        stats.add_session(session)
        
        result = stats.to_dict()
        
        assert result['completed_sessions'] == 1
        assert result['total_minutes'] == 25
        assert result['average_session_time'] == 1500
        assert result['current_streak'] == 1
        assert result['session_count'] == 1
