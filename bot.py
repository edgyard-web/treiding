<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Trading Bot Terminal</title>
    <script src="https://telegram.org/js/telegram-web-app.js"></script>
    <style>
        :root {
            --bg-color: #0b0e11;
            --card-bg: #1e2329;
            --text-main: #eaecef;
            --text-muted: #848e9c;
            --accent: #f3ba2f;
            --green: #2ebd85;
            --red: #f6465d;
        }

        body { 
            background-color: var(--bg-color); 
            color: var(--text-main); 
            font-family: -apple-system, BlinkMacSystemFont, sans-serif; 
            margin: 0; 
            padding: 15px;
            user-select: none;
        }

        .card { 
            background: var(--card-bg); 
            border-radius: 12px; 
            padding: 16px; 
            margin-bottom: 15px; 
            border: 1px solid #30363d; 
        }

        h3 { 
            color: var(--accent); 
            margin: 0 0 15px 0; 
            text-align: center; 
            font-size: 14px; 
            text-transform: uppercase; 
            letter-spacing: 1px;
        }

        label { 
            font-size: 10px; 
            color: var(--text-muted); 
            margin-bottom: 4px; 
            display: block; 
            text-transform: uppercase; 
        }

        input, select { 
            width: 100%; 
            padding: 12px; 
            background: #2b3139; 
            border: 1px solid #474d57; 
            color: white; 
            border-radius: 8px; 
            box-sizing: border-box; 
            margin-bottom: 12px; 
            font-size: 14px; 
            outline: none;
            transition: border-color 0.2s;
        }

        input:focus { border-color: var(--accent); }

        .grid { 
            display: grid; 
            grid-template-columns: 1fr 1fr; 
            gap: 12px; 
        }

        .btn { 
            width: 100%; 
            padding: 15px; 
            border: none; 
            border-radius: 10px; 
            font-weight: bold; 
            font-size: 14px;
            cursor: pointer; 
            transition: opacity 0.2s;
        }

        .btn-connect { 
            background: var(--accent); 
            color: #181a20; 
            margin-bottom: 8px; 
        }

        .btn-start { 
            background: var(--green); 
            color: white; 
        }

        .btn-stop { 
            background: var(--red); 
            color: white; 
            margin-top: 10px; 
        }

        #status { 
            text-align: center; 
            font-size: 12px; 
            margin-top: 10px; 
            color: var(--accent); 
            min-height: 18px;
            font-weight: bold;
        }

        .balance-box {
            text-align: center;
            border: 1px solid var(--accent);
            border-radius: 10px;
            padding: 10px;
            margin-bottom: 15px;
            display: none;
        }

        .balance-value {
            font-size: 22px;
            color: var(--green);
            font-weight: bold;
        }
    </style>
</head>
<body>

    <div id="balanceContainer" class="balance-box">
        <div style="font-size: 10px; color: var(--text-muted);">АКТИВНЫЙ БАЛАНС (USDT)</div>
        <div id="balanceVal" class="balance-value">0.00</div>
    </div>

    <div class="card">
        <h3>🌐 ПОДКЛЮЧЕНИЕ</h3>
        <label>Биржа</label>
        <select id="exchangeId">
            <option value="binance">Binance</option>
            <option value="bybit">Bybit</option>
            <option value="okx">OKX</option>
            <option value="bitget">Bitget</option>
            <option value="mexc">MEXC</option>
            <option value="gateio">Gate.io</option>
            <option value="huobi">HTX</option>
        </select>

        <label>API Key</label>
        <input type="password" id="apiKey" placeholder="Вставьте ключ">
        
        <label>Secret Key</label>
        <input type="password" id="apiSecret" placeholder="Вставьте секрет">

        <button class="btn btn-connect" onclick="handleAction('connect')">ПОДКЛЮЧИТЬ АККАУНТ</button>
    </div>

    <div class="card">
        <h3>⚙️ СТРАТЕГИЯ ТОРГОВЛИ</h3>
        <div class="grid">
            <div>
                <label>Аномалия (%)</label>
                <input type="number" id="anomaly" value="5.0" step="0.5">
            </div>
            <div>
                <label>Сумма (USDT)</label>
                <input type="number" id="amount" value="10">
            </div>
        </div>

        <div class="grid">
            <div>
                <label>Take Profit (%)</label>
                <input type="number" id="tp" value="2.0" step="0.1">
            </div>
            <div>
                <label>Stop Loss (%)</label>
                <input type="number" id="sl" value="1.0" step="0.1">
            </div>
        </div>

        <button class="btn btn-start" onclick="handleAction('start_all')">ЗАПУСТИТЬ СКАНЕР</button>
        <button class="btn btn-stop" onclick="handleAction('stop')">ОСТАНОВИТЬ</button>
        
        <div id="status"></div>
    </div>

    <script>
        const tg = window.Telegram.WebApp;
        tg.expand();
        tg.ready();

        async function handleAction(type) {
            const status = document.getElementById('status');
            const data = {
                chat_id: tg.initDataUnsafe?.user?.id,
                action: type,
                exchangeId: document.getElementById('exchangeId').value,
                key: document.getElementById('apiKey').value,
                secret: document.getElementById('apiSecret').value,
                anomaly: document.getElementById('anomaly').value,
                amount: document.getElementById('amount').value,
                tp: document.getElementById('tp').value,
                sl: document.getElementById('sl').value
            };

            status.innerText = "⏳ ВЫПОЛНЕНИЕ...";

            try {
                // Отправляем данные на сервер (Python bot)
                const response = await fetch('/api/data', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(data)
                });

                if (response.ok) {
                    status.innerText = "✅ КОМАНДА ПРИНЯТА";
                    if(type === 'connect') {
                        document.getElementById('balanceContainer').style.display = 'block';
                    }
                    // Через 2 секунды закрываем приложение, чтобы увидеть ответ бота в чате
                    setTimeout(() => tg.close(), 2000);
                } else {
                    status.innerText = "❌ ОШИБКА СЕРВЕРА";
                }
            } catch (e) {
                status.innerText = "❌ ОШИБКА СВЯЗИ";
                // Если fetch не сработал (например, бот не запущен), пробуем sendData как запасной вариант
                tg.sendData(JSON.stringify(data));
            }
        }
    </script>
</body>
</html>
