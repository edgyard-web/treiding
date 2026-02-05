<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Trading Scanner Pro</title>
    <script src="https://telegram.org/js/telegram-web-app.js"></script>
    <style>
        :root { --bg: #0b0e11; --card: #1e2329; --accent: #f3ba2f; --text: #eaecef; }
        body { background: var(--bg); color: var(--text); font-family: sans-serif; padding: 15px; margin: 0; }
        .card { background: var(--card); border-radius: 12px; padding: 16px; margin-bottom: 15px; border: 1px solid #30363d; }
        h3 { color: var(--accent); margin: 0 0 15px 0; text-align: center; font-size: 14px; text-transform: uppercase; }
        label { font-size: 10px; color: #848e9c; display: block; margin-bottom: 4px; }
        input, select { width: 100%; padding: 12px; background: #2b3139; border: 1px solid #474d57; color: white; border-radius: 8px; box-sizing: border-box; margin-bottom: 12px; }
        .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
        .btn { width: 100%; padding: 15px; border: none; border-radius: 10px; font-weight: bold; cursor: pointer; background: var(--accent); color: #181a20; }
        #status { text-align: center; font-size: 12px; margin-top: 10px; color: var(--accent); }
    </style>
</head>
<body>

    <div class="card">
        <h3>🌐 НАСТРОЙКА СЕРВЕРА</h3>
        <label>URL твоего сервера (из Serveo/Ngrok)</label>
        <input type="text" id="serverUrl" placeholder="https://your-id.serveo.net">
    </div>

    <div class="card">
        <h3>🔑 API КЛЮЧИ</h3>
        <select id="exId">
            <option value="binance">Binance</option>
            <option value="bybit">Bybit</option>
            <option value="okx">OKX</option>
        </select>
        <input type="password" id="apiKey" placeholder="API Key">
        <input type="password" id="apiSecret" placeholder="Secret Key">
        
        <div class="grid">
            <div><label>Take Profit %</label><input type="number" id="tp" value="2.0"></div>
            <div><label>Stop Loss %</label><input type="number" id="sl" value="1.0"></div>
        </div>

        <button class="btn" onclick="sendData()">ПОДКЛЮЧИТЬ И ЗАПУСТИТЬ</button>
        <div id="status"></div>
    </div>

    <script>
        const tg = window.Telegram.WebApp;
        tg.expand();

        async function sendData() {
            const baseUrl = document.getElementById('serverUrl').value.replace(/\/$/, "");
            const st = document.getElementById('status');
            
            if (!baseUrl) {
                st.innerText = "❌ Укажите URL сервера!";
                return;
            }

            const data = {
                chat_id: tg.initDataUnsafe?.user?.id,
                ex: document.getElementById('exId').value,
                key: document.getElementById('apiKey').value,
                sec: document.getElementById('apiSecret').value,
                tp: document.getElementById('tp').value,
                sl: document.getElementById('sl').value
            };

            st.innerText = "⏳ ОТПРАВКА НА СЕРВЕР...";

            try {
                const response = await fetch(`${baseUrl}/api/data`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(data)
                });

                if (response.ok) {
                    st.innerText = "✅ ДАННЫЕ ПРИНЯТЫ!";
                    setTimeout(() => tg.close(), 1500);
                } else {
                    st.innerText = "❌ ОШИБКА СЕРВЕРА";
                }
            } catch (e) {
                st.innerText = "❌ НЕ УДАЛОСЬ СВЯЗАТЬСЯ С СЕРВЕРОМ";
                console.error(e);
            }
        }
    </script>
</body>
</html>
