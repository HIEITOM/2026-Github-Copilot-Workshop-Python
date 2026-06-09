"""Statistics モデル - 統計情報を管理"""
from typing import List, Optional
from datetime import datetime


class Statistics:
    """統計情報を表すモデルクラス"""
    
    def __init__(self):
        """統計情報を初期化"""
        self.completed_sessions = 0
        self.total_seconds = 0
        self.sessions: List = []
        self.date: Optional[datetime] = None
    
    def add_session(self, session) -> None:
        """
        セッションを統計情報に追加
        
        Args:
            session: Session オブジェクト
        """
        if session.completed:
            self.completed_sessions += 1
            self.total_seconds += session.get_duration()
            self.sessions.append(session)
    
    def get_total_minutes(self) -> int:
        """
        累積作業時間を分単位で取得
        
        Returns:
            累積作業時間（分）
        """
        return int(self.total_seconds / 60)
    
    def get_average_session_time(self) -> float:
        """
        平均セッション時間を取得（秒）
        
        Returns:
            平均セッション時間（秒）。セッションがない場合は 0
        """
        if self.completed_sessions == 0:
            return 0.0
        return self.total_seconds / self.completed_sessions
    
    def get_current_streak(self) -> int:
        """
        連続完了セッション数を取得
        
        Returns:
            連続して完了しているセッション数
        """
        if not self.sessions:
            return 0
        
        streak = 0
        for session in reversed(self.sessions):
            if session.completed:
                streak += 1
            else:
                break
        return streak
    
    def to_dict(self) -> dict:
        """
        統計情報を辞書形式に変換
        
        Returns:
            統計情報の辞書表現
        """
        return {
            'completed_sessions': self.completed_sessions,
            'total_minutes': self.get_total_minutes(),
            'average_session_time': self.get_average_session_time(),
            'current_streak': self.get_current_streak(),
            'session_count': len(self.sessions)
        }
    
    def __repr__(self) -> str:
        return (f"Statistics(completed={self.completed_sessions}, "
                f"total_minutes={self.get_total_minutes()}, "
                f"streak={self.get_current_streak()})")
