"""Session モデル - セッションの状態と振る舞いを定義"""
from datetime import datetime
from typing import Optional


class Session:
    """ポモドーロセッションを表すモデルクラス"""
    
    def __init__(self, session_id: Optional[int] = None, session_type: str = 'work'):
        """
        セッションを初期化
        
        Args:
            session_id: セッションID（Noneの場合は後で割り当て）
            session_type: セッションタイプ ('work' または 'break')
        """
        self.id = session_id
        self.session_type = session_type  # 'work' または 'break'
        self.start_time: Optional[datetime] = None
        self.end_time: Optional[datetime] = None
        self.completed = False
    
    def start(self, start_time: datetime) -> None:
        """
        セッションを開始する
        
        Args:
            start_time: セッション開始時刻
        """
        self.start_time = start_time
    
    def stop(self, end_time: datetime) -> None:
        """
        セッションを終了する
        
        Args:
            end_time: セッション終了時刻
        """
        self.end_time = end_time
        self.completed = True
    
    def get_duration(self) -> float:
        """
        セッションの実際の作業時間を秒単位で計算
        
        Returns:
            セッション期間（秒）。開始・終了時刻がない場合は 0
        """
        if self.start_time and self.end_time:
            return (self.end_time - self.start_time).total_seconds()
        return 0.0
    
    def is_active(self) -> bool:
        """
        セッションが進行中かどうかを判定
        
        Returns:
            開始済みで未終了の場合 True
        """
        return self.start_time is not None and self.end_time is None
    
    def __repr__(self) -> str:
        return (f"Session(id={self.id}, type={self.session_type}, "
                f"start={self.start_time}, end={self.end_time}, "
                f"completed={self.completed})")
