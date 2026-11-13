// 讀取同一層目錄下的 index.js
const { startTimer } = require('./index');

console.log("開始測試計時器...");

// 設定倒數 5 秒
startTimer(
    5, 
    (timeLeft) => {
        console.log(`⏳ 剩下 ${timeLeft} 秒...`);
    }, 
    () => {
        console.log("⏰ 時間到！測試成功！");
    }
);