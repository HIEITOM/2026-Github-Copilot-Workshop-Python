"""時間計算ユーティリティ"""
from datetime import datetime, timezone
from typing import Tuple


def format_time(seconds: int) -> str:
    """
    秒をMM:SS形式に変換
    
    Args:
        seconds: 秒数
    
    Returns:
        MM:SS形式の時間文字列
    
    Examples:
        >>> format_time(1500)
        '25:00'
        >>> format_time(65)
        '01:05'
    """
    minutes = seconds // 60
    secs = seconds % 60
    return f"{minutes:02d}:{secs:02d}"


def seconds_to_minutes(seconds: float) -> int:
    """
    秒を分に変換（切り捨て）
    
    Args:
        seconds: 秒数
    
    Returns:
        分単位の値
    
    Examples:
        >>> seconds_to_minutes(1500)
        25
        >>> seconds_to_minutes(65)
        1
    """
    return int(seconds // 60)


def get_today_date() -> datetime:
    """
    本日の日付（日本時間）を取得（時刻は00:00:00）
    
    Returns:
        本日の日付（時刻は00:00:00）
    """
    today = datetime.now().date()
    return datetime.combine(today, datetime.min.time())


def get_datetime_now() -> datetime:
    """
    現在時刻を取得
    
    Returns:
        現在時刻（datetime）
    """
    return datetime.now()


def parse_time_string(time_str: str) -> Tuple[int, int]:
    """
    'HH:MM' または 'MM:SS' 形式の文字列をパース
    
    Args:
        time_str: 'HH:MM' または 'MM:SS' 形式の文字列
    
    Returns:
        (分, 秒) のタプル
    
    Raises:
        ValueError: 不正な形式の場合
    
    Examples:
        >>> parse_time_string('25:00')
        (25, 0)
        >>> parse_time_string('01:30')
        (1, 30)
    """
    try:
        parts = time_str.split(':')
        if len(parts) != 2:
            raise ValueError(f"Invalid time format: {time_str}")
        minutes = int(parts[0])
        seconds = int(parts[1])
        if not (0 <= seconds < 60):
            raise ValueError(f"Seconds must be 0-59: {seconds}")
        return minutes, seconds
    except (ValueError, IndexError) as e:
        raise ValueError(f"Cannot parse time string '{time_str}': {str(e)}")
