"""時間計算ユーティリティのテスト"""
import pytest
from datetime import datetime
from pomodoro.utils.time_utils import (
    format_time,
    seconds_to_minutes,
    get_today_date,
    get_datetime_now,
    parse_time_string
)


@pytest.mark.unit
class TestFormatTime:
    """format_time関数のテスト"""
    
    def test_format_time_25_minutes(self):
        """25分（1500秒）をMM:SS形式に変換"""
        result = format_time(1500)
        assert result == "25:00"
    
    def test_format_time_1_minute_5_seconds(self):
        """1分5秒（65秒）をMM:SS形式に変換"""
        result = format_time(65)
        assert result == "01:05"
    
    def test_format_time_zero(self):
        """0秒をMM:SS形式に変換"""
        result = format_time(0)
        assert result == "00:00"
    
    def test_format_time_59_seconds(self):
        """59秒をMM:SS形式に変換"""
        result = format_time(59)
        assert result == "00:59"
    
    def test_format_time_1_hour(self):
        """1時間（3600秒）をMM:SS形式に変換"""
        result = format_time(3600)
        assert result == "60:00"
    
    def test_format_time_padding_zeros(self):
        """ゼロパディングが正しく適用されることをテスト"""
        result = format_time(605)  # 10分5秒
        assert result == "10:05"


@pytest.mark.unit
class TestSecondsToMinutes:
    """seconds_to_minutes関数のテスト"""
    
    def test_seconds_to_minutes_1500(self):
        """1500秒を分に変換"""
        result = seconds_to_minutes(1500)
        assert result == 25
    
    def test_seconds_to_minutes_65(self):
        """65秒を分に変換（切り捨て）"""
        result = seconds_to_minutes(65)
        assert result == 1
    
    def test_seconds_to_minutes_59(self):
        """59秒を分に変換（切り捨て）"""
        result = seconds_to_minutes(59)
        assert result == 0
    
    def test_seconds_to_minutes_zero(self):
        """0秒を分に変換"""
        result = seconds_to_minutes(0)
        assert result == 0
    
    def test_seconds_to_minutes_3600(self):
        """3600秒を分に変換"""
        result = seconds_to_minutes(3600)
        assert result == 60


@pytest.mark.unit
class TestGetTodayDate:
    """get_today_date関数のテスト"""
    
    def test_get_today_date_format(self):
        """本日の日付が正しくフォーマットされることをテスト"""
        today = get_today_date()
        
        # 時刻が00:00:00であることを確認
        assert today.hour == 0
        assert today.minute == 0
        assert today.second == 0
    
    def test_get_today_date_type(self):
        """戻り値がdatetimeオブジェクトであることをテスト"""
        today = get_today_date()
        assert isinstance(today, datetime)


@pytest.mark.unit
class TestGetDatetimeNow:
    """get_datetime_now関数のテスト"""
    
    def test_get_datetime_now_type(self):
        """戻り値がdatetimeオブジェクトであることをテスト"""
        now = get_datetime_now()
        assert isinstance(now, datetime)
    
    def test_get_datetime_now_recent(self):
        """戻り値が現在時刻に近いことをテスト"""
        before = datetime.now()
        now = get_datetime_now()
        after = datetime.now()
        
        assert before <= now <= after


@pytest.mark.unit
class TestParseTimeString:
    """parse_time_string関数のテスト"""
    
    def test_parse_time_string_25_00(self):
        """'25:00'をパース"""
        minutes, seconds = parse_time_string('25:00')
        assert minutes == 25
        assert seconds == 0
    
    def test_parse_time_string_01_30(self):
        """'01:30'をパース"""
        minutes, seconds = parse_time_string('01:30')
        assert minutes == 1
        assert seconds == 30
    
    def test_parse_time_string_00_59(self):
        """'00:59'をパース"""
        minutes, seconds = parse_time_string('00:59')
        assert minutes == 0
        assert seconds == 59
    
    def test_parse_time_string_invalid_format(self):
        """無効なフォーマットでエラーが発生することをテスト"""
        with pytest.raises(ValueError):
            parse_time_string('25-00')
    
    def test_parse_time_string_missing_colon(self):
        """コロンがない場合エラーが発生することをテスト"""
        with pytest.raises(ValueError):
            parse_time_string('2500')
    
    def test_parse_time_string_invalid_seconds(self):
        """秒が60以上の場合エラーが発生することをテスト"""
        with pytest.raises(ValueError):
            parse_time_string('25:60')
    
    def test_parse_time_string_negative_seconds(self):
        """負の秒の場合エラーが発生することをテスト"""
        with pytest.raises(ValueError):
            parse_time_string('25:-1')
    
    def test_parse_time_string_non_numeric(self):
        """非数値の場合エラーが発生することをテスト"""
        with pytest.raises(ValueError):
            parse_time_string('ab:cd')
