// 建立一個簡單的倒數計時器
function startTimer(seconds, onTick, onComplete) {
    let timeLeft = seconds;
    
    const interval = setInterval(() => {
        timeLeft--;
        if (onTick) onTick(timeLeft);

        if (timeLeft <= 0) {
            clearInterval(interval);
            if (onComplete) onComplete();
        }
    }, 1000);
    
    return interval; 
}

// 確保有這一行！將功能匯出
module.exports = {
    startTimer
};
// 將功能匯出，讓外部可以使用
module.exports = {
    startTimer
};