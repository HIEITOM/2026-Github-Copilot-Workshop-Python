/**
 * ポモドーロタイマー - フロントエンド JavaScript
 * 時刻管理とUI更新を担当
 */

class PomodoroTimer {
    constructor() {
        // 設定
        this.WORK_DURATION = 25 * 60;      // 25分（秒）
        this.BREAK_DURATION = 5 * 60;      // 5分（秒）
        
        // 状態
        this.remainingSeconds = this.WORK_DURATION;
        this.isRunning = false;
        this.currentSessionType = 'work';   // 'work' または 'break'
        this.sessionId = null;
        this.completedSessions = 0;
        this.totalMinutes = 0;
        
        // DOM要素取得
        this.timerDisplay = document.getElementById('timerDisplay');
        this.startBtn = document.getElementById('startBtn');
        this.resetBtn = document.getElementById('resetBtn');
        this.sessionTypeDisplay = document.getElementById('sessionType');
        this.completedDisplay = document.getElementById('completedSessions');
        this.totalMinutesDisplay = document.getElementById('totalMinutes');
        this.messageEl = document.getElementById('message');
        this.progressCircle = document.getElementById('progressCircle');
        
        // イベントリスナー設定
        this.setupEventListeners();
        
        // 初期表示
        this.updateDisplay();
    }
    
    setupEventListeners() {
        /**ボタンイベント設定 */
        this.startBtn.addEventListener('click', () => this.toggleTimer());
        this.resetBtn.addEventListener('click', () => this.reset());
    }
    
    toggleTimer() {
        /**タイマー開始・停止を切り替え */
        if (this.isRunning) {
            this.stop();
        } else {
            this.start();
        }
    }
    
    async start() {
        /**タイマーを開始 */
        if (this.isRunning) return;
        
        try {
            // API呼び出し（セッション開始）
            const response = await fetch('/api/health');
            if (!response.ok) {
                throw new Error('API接続失敗');
            }
            
            this.isRunning = true;
            this.startBtn.textContent = '停止';
            this.startBtn.style.background = 'linear-gradient(135deg, #f44336 0%, #e91e63 100%)';
            this.resetBtn.disabled = true;
            
            // タイマー開始
            this.timerInterval = setInterval(() => this.tick(), 1000);
            
            this.showMessage('セッション開始！', 'success');
        } catch (error) {
            this.showMessage('エラー: ' + error.message, 'error');
        }
    }
    
    stop() {
        /**タイマーを停止 */
        this.isRunning = false;
        clearInterval(this.timerInterval);
        
        this.startBtn.textContent = '開始';
        this.startBtn.style.background = '';
        this.resetBtn.disabled = false;
        
        this.showMessage('セッション停止', 'success');
    }
    
    tick() {
        /**1秒ごとのカウントダウン */
        if (this.remainingSeconds > 0) {
            this.remainingSeconds--;
            this.updateDisplay();
            this.updateProgress();
        } else {
            // セッション終了
            this.completeSession();
        }
    }
    
    completeSession() {
        /**セッション完了処理 */
        this.stop();
        this.completedSessions++;
        this.totalMinutes += (this.currentSessionType === 'work' ? 25 : 5);
        
        // 次のセッションへ切り替え
        this.currentSessionType = this.currentSessionType === 'work' ? 'break' : 'work';
        this.remainingSeconds = this.currentSessionType === 'work' 
            ? this.WORK_DURATION 
            : this.BREAK_DURATION;
        
        // 統計更新
        this.updateStats();
        this.updateDisplay();
        
        // 通知
        const message = this.currentSessionType === 'work' 
            ? '休憩終了！作業開始！'
            : 'セッション完了！休憩タイム 🎉';
        this.showMessage(message, 'success');
        
        // 音声通知（オプション）
        this.playNotificationSound();
    }
    
    reset() {
        /**タイマーをリセット */
        this.stop();
        this.remainingSeconds = this.currentSessionType === 'work' 
            ? this.WORK_DURATION 
            : this.BREAK_DURATION;
        this.updateDisplay();
        this.showMessage('リセットしました', 'success');
    }
    
    updateDisplay() {
        /**タイマー表示を更新 */
        const minutes = Math.floor(this.remainingSeconds / 60);
        const seconds = this.remainingSeconds % 60;
        const timeString = `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
        this.timerDisplay.textContent = timeString;
        
        // セッションタイプ表示
        this.sessionTypeDisplay.textContent = this.currentSessionType === 'work' ? '作業中' : '休憩中';
    }
    
    updateProgress() {
        /**円形プログレスバーを更新 */
        const totalDuration = this.currentSessionType === 'work' 
            ? this.WORK_DURATION 
            : this.BREAK_DURATION;
        const progress = (this.remainingSeconds / totalDuration) * 100;
        const circumference = 565; // 2 * π * r (r=90)
        const offset = circumference * (1 - progress / 100);
        this.progressCircle.style.strokeDashoffset = offset;
    }
    
    updateStats() {
        /**統計情報を更新 */
        this.completedDisplay.textContent = this.completedSessions;
        this.totalMinutesDisplay.textContent = this.totalMinutes;
    }
    
    showMessage(text, type = 'success') {
        /**メッセージを表示 */
        this.messageEl.textContent = text;
        this.messageEl.className = `message show ${type}`;
        
        // 3秒後に非表示
        setTimeout(() => {
            this.messageEl.className = 'message hidden';
        }, 3000);
    }
    
    playNotificationSound() {
        /**通知音を再生（ブラウザのビープ音） */
        // Web Audio API を使用
        try {
            const audioContext = new (window.AudioContext || window.webkitAudioContext)();
            const oscillator = audioContext.createOscillator();
            const gainNode = audioContext.createGain();
            
            oscillator.connect(gainNode);
            gainNode.connect(audioContext.destination);
            
            oscillator.frequency.value = 800;
            oscillator.type = 'sine';
            
            gainNode.gain.setValueAtTime(0.3, audioContext.currentTime);
            gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.3);
            
            oscillator.start(audioContext.currentTime);
            oscillator.stop(audioContext.currentTime + 0.3);
        } catch (e) {
            console.log('通知音の再生に失敗', e);
        }
    }
}

// ページロード時にタイマーを初期化
document.addEventListener('DOMContentLoaded', () => {
    window.timer = new PomodoroTimer();
    console.log('ポモドーロタイマーが起動しました');
});