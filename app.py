import os
import datetime
import requests
from flask import Flask, render_template_string, request, session

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "badsah_don_super_secret_key_99")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "badsah123")

PUBLIC_USAGE_LOGS = []

BASE_STYLE = """
<style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', sans-serif; }
    body {
        background: radial-gradient(circle at top right, #4a1c11 0%, #1a0d08 40%, #090e0b 100%);
        color: #ffffff; min-height: 100vh; display: flex; flex-direction: column; align-items: center; padding: 20px 15px;
    }
    .top-nav { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; max-width: 450px; width: 100%; margin-bottom: 18px; }
    .btn-pill {
        padding: 10px 16px; border-radius: 10px; font-size: 13px; font-weight: 700; text-decoration: none;
        text-transform: uppercase; border: 1px solid rgba(255, 255, 255, 0.2); display: inline-flex; align-items: center; gap: 8px;
    }
    .btn-green { background: linear-gradient(135deg, #27ae60, #16a085); color: #fff; }
    .btn-orange { background: linear-gradient(135deg, #f39c12, #d35400); color: #111; }
    .admin-stack { display: flex; flex-direction: column; align-items: center; gap: 10px; width: 100%; max-width: 450px; margin-bottom: 25px; }
    .btn-dark {
        background-color: #111a14; color: #82e0aa; border: 1px solid #27ae60; padding: 10px 20px;
        border-radius: 8px; font-size: 13px; font-weight: 600; text-decoration: none; display: inline-flex; align-items: center; gap: 8px; cursor: pointer;
    }
    .status-dot { width: 10px; height: 10px; background-color: #2ecc71; border-radius: 50%; display: inline-block; box-shadow: 0 0 6px #2ecc71; }
    .dashboard-card {
        background: linear-gradient(180deg, rgba(16, 36, 26, 0.9) 0%, rgba(10, 20, 15, 0.95) 100%);
        border: 1.5px solid #2ecc71; border-radius: 16px; padding: 25px 18px; width: 100%; max-width: 450px; text-align: center;
    }
    .owner-title { color: #f1c40f; font-size: 22px; font-weight: 800; margin-bottom: 6px; }
    .subtitle { color: #a3e4d7; font-size: 13px; margin-bottom: 18px; }
    .card-buttons { display: flex; flex-direction: column; gap: 14px; }
    .btn-large {
        width: 100%; padding: 15px; border-radius: 10px; font-size: 14px; font-weight: 700;
        text-decoration: none; text-transform: uppercase; border: 1px solid rgba(255, 255, 255, 0.25); cursor: pointer;
    }
    .card-green { background: linear-gradient(135deg, #1abc9c 0%, #0e6655 100%); color: #fff; }
    .card-orange { background: linear-gradient(135deg, #f39c12 0%, #9c640c 100%); color: #111; }
    .card-red { background: linear-gradient(135deg, #e74c3c 0%, #922b21 100%); color: #fff; }
    input, textarea {
        width: 100%; padding: 12px; margin-bottom: 12px; border-radius: 8px; border: 1px solid #2ecc71;
        background: #0d1712; color: #fff; font-size: 14px;
    }
    label { display: block; text-align: left; font-size: 12px; color: #a3e4d7; margin-bottom: 5px; }
    .alert-ok { background: rgba(46, 204, 113, 0.2); border: 1px solid #2ecc71; color: #82e0aa; padding: 12px; border-radius: 8px; margin-bottom: 15px; font-size: 13px; text-align: left; }
    .alert-err { background: rgba(231, 76, 60, 0.2); border: 1px solid #e74c3c; color: #f5b7b1; padding: 12px; border-radius: 8px; margin-bottom: 15px; font-size: 13px; text-align: left; }
    .privacy-note { background: #09110d; border: 1px dashed #27ae60; border-radius: 8px; padding: 8px; margin-bottom: 15px; font-size: 11px; color: #82e0aa; }
    .log-box { background: #09110d; border: 1px solid #1e8449; border-radius: 8px; padding: 10px; margin-bottom: 10px; text-align: left; font-size: 12px; }
    .log-time { color: #f1c40f; font-weight: bold; }
</style>
"""

HOME_HTML = f"""
<!DOCTYPE html>
<html>
<head><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>BADSAH DON - Public Server Hub</title>{BASE_STYLE}</head>
<body>
    <div class="top-nav">
        <a href="/" class="btn-pill btn-green">HOME HUB</a>
        <a href="/messenger" class="btn-pill btn-green">MESSENGER BOT</a>
        <a href="/convo" class="btn-pill btn-green">DISCORD SERVER</a>
        <a href="/post" class="btn-pill btn-orange">TELEGRAM SERVER</a>
        <a href="/checker" class="btn-pill btn-orange">URL CHECKER</a>
    </div>
    <div class="admin-stack">
        <a href="/admin" class="btn-dark">OWNER ADMIN PANEL <span class="status-dot"></span></a>
    </div>
    <div class="dashboard-card">
        <div class="owner-title">OWNER: BADSAH DON</div>
        <div class="subtitle">Free Public Bot & Cloud Server Hub</div>
        <div class="privacy-note">100% Safe Public Mode: Aapka token server par save nahi hota.</div>
        <div class="card-buttons">
            <a href="/messenger" class="btn-large card-green">PUBLIC MESSENGER PAGE BOT</a>
            <a href="/convo" class="btn-large card-orange">PUBLIC DISCORD WEBHOOK SERVER</a>
            <a href="/post" class="btn-large card-green">PUBLIC TELEGRAM BOT SERVER</a>
            <a href="/checker" class="btn-large card-orange">PUBLIC LIVE URL CHECKER</a>
        </div>
    </div>
</body>
</html>
"""

MESSENGER_HTML = f"""
<!DOCTYPE html>
<html>
<head><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>PUBLIC MESSENGER BOT - BADSAH DON</title>{BASE_STYLE}</head>
<body>
    <div class="dashboard-card">
        <div class="owner-title">MESSENGER PAGE BOT</div>
        <div class="subtitle">Official Meta Graph API (Public Tool)</div>
        <div class="privacy-note">Apne Facebook Page ka Access Token aur User PSID daalein.</div>

        {{% if ok_msg %}}<div class="alert-ok">{{{{ ok_msg }}}}</div>{{% endif %}}
        {{% if err_msg %}}<div class="alert-err">{{{{ err_msg }}}}</div>{{% endif %}}

        <form method="POST" enctype="multipart/form-data">
            <label>1. Apna Facebook Page Access Token Daalein:</label>
            <input type="password" name="page_token" placeholder="EAABsbCS1iHgBO..." required>
            
            <label>2. Recipient PSID (Jis user ne aapke Page par message kiya ho):</label>
            <input type="text" name="psid" placeholder="Enter User PSID (e.g. 748291038472)" required>
            
            <label>3. Message Likhein YA .txt File Upload Karein:</label>
            <textarea name="message" rows="3" placeholder="Type your reply message..."></textarea>
            <input type="file" name="msg_file" accept=".txt">
            
            <button type="submit" class="btn-large card-green">SEND MESSENGER REPLY</button>
        </form>
        <br>
        <a href="/" class="btn-dark">← BACK TO HOME HUB</a>
    </div>
</body>
</html>
"""

SUBPAGE_HTML = f"""
<!DOCTYPE html>
<html>
<head><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>{{{{ title }}}} - BADSAH DON</title>{BASE_STYLE}</head>
<body>
    <div class="dashboard-card">
        <div class="owner-title">{{{{ title }}}}</div>
        <div class="subtitle">{{{{ desc }}}}</div>
        {{% if ok_msg %}}<div class="alert-ok">{{{{ ok_msg }}}}</div>{{% endif %}}
        {{% if err_msg %}}<div class="alert-err">{{{{ err_msg }}}}</div>{{% endif %}}
        <form method="POST" enctype="multipart/form-data">
            <input type="text" name="input_key" placeholder="{{{{ placeholder1 }}}}" required>
            {{% if show_textarea %}}
            <textarea name="input_data" rows="3" placeholder="{{{{ placeholder2 }}}}"></textarea>
            <label>Ya .txt File Upload Karein:</label>
            <input type="file" name="txt_file" accept=".txt">
            {{% endif %}}
            <button type="submit" class="btn-large card-green">{{{{ btn_text }}}}</button>
        </form>
        <br>
        <a href="/" class="btn-dark">← BACK TO HOME HUB</a>
    </div>
</body>
</html>
"""

ADMIN_HTML = f"""
<!DOCTYPE html>
<html>
<head><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>ADMIN PANEL - BADSAH DON</title>{BASE_STYLE}</head>
<body>
    <div class="dashboard-card">
        <div class="owner-title">OWNER ADMIN PANEL</div>
        <div class="subtitle">BADSAH DON - Public Traffic Monitor</div>
        {{% if err_msg %}}<div class="alert-err">{{{{ err_msg }}}}</div>{{% endif %}}
        {{% if not logged_in %}}
        <form method="POST">
            <input type="password" name="password" placeholder="Enter Owner Password" required>
            <button type="submit" class="btn-large card-orange">LOGIN</button>
        </form>
        {{% else %}}
        <div class="alert-ok">Total Public Tasks Run: {{{{ logs|length }}}}</div>
        {{% for log in logs %}}
            <div class="log-box">
                <div class="log-time">[{{{{ log.time }}}}] {{{{ log.tool }}}}</div>
                <div><b>Result:</b> {{{{ log.status }}}}</div>
            </div>
        {{% else %}}
            <p style="color:#a3e4d7; font-size:13px; margin-bottom:15px;">Abhi tak kisi public user ne task nahi chalaya hai.</p>
        {{% endfor %}}
        <form method="POST" style="margin-top:10px;">
            <input type="hidden" name="action" value="clear">
            <button type="submit" class="btn-large card-red">CLEAR STATS</button>
        </form>
        {{% endif %}}
        <br>
        <a href="/" class="btn-dark">← BACK TO HOME HUB</a>
    </div>
</body>
</html>
"""

def record_usage(tool_name, status):
    now = datetime.datetime.now().strftime("%d-%b %H:%M:%S")
    PUBLIC_USAGE_LOGS.insert(0, {"time": now, "tool": tool_name, "status": status})

@app.route('/')
def home():
    return render_template_string(HOME_HTML)

@app.route('/messenger', methods=['GET', 'POST'])
def messenger():
    ok_msg, err_msg = None, None
    if request.method == 'POST':
        token = request.form.get('page_token', '').strip()
        psid = request.form.get('psid', '').strip()
        msg_text = request.form.get('message', '').strip()
        uploaded_file = request.files.get('msg_file')

        messages_to_send = []
        if uploaded_file and uploaded_file.filename.endswith('.txt'):
            content = uploaded_file.read().decode('utf-8', errors='ignore')
            messages_to_send = [line.strip() for line in content.splitlines() if line.strip()][:10]
        elif msg_text:
            messages_to_send = [msg_text]

        if not messages_to_send:
            err_msg = "Kripya message likhein ya .txt file upload karein."
        else:
            sent_count = 0
            url = f"https://facebook.com{token}"
            for line in messages_to_send:
                payload = {"recipient": {"id": psid}, "message": {"text": line}, "messaging_type": "RESPONSE"}
                try:
                    res = requests.post(url, json=payload, timeout=10)
                    if res.status_code == 200:
                        sent_count += 1
                    else:
                        err_data = res.json().get('error', {}).get('message', 'Invalid Page Token ya PSID')
                        err_msg = f"Meta API Error: {err_data}"
                        record_usage("PUBLIC MESSENGER", "Failed")
                        break
                except Exception as e:
                    err_msg = f"Connection Error: {str(e)}"
                    break
            if sent_count > 0:
                ok_msg = f"Safaltapoorvak {sent_count} message bhej diye gaye! (Aapka token delete kar diya gaya hai)"
                record_usage("PUBLIC MESSENGER", f"Success ({sent_count} msgs)")

    return render_template_string(MESSENGER_HTML, ok_msg=ok_msg, err_msg=err_msg)

@app.route('/convo', methods=['GET', 'POST'])
def convo():
    ok_msg, err_msg = None, None
    if request.method == 'POST':
        webhook_url = request.form.get('input_key', '').strip()
        message = request.form.get('input_data', '').strip()
        txt_file = request.files.get('txt_file')
        lines = []
        if txt_file and txt_file.filename.endswith('.txt'):
            lines = [l.strip() for l in txt_file.read().decode('utf-8', errors='ignore').splitlines() if l.strip()][:10]
        elif message:
            lines = [message]
        try:
            sent = 0
            for line in lines:
                res = requests.post(webhook_url, json={"content": line, "username": "BADSAH DON PUBLIC BOT"}, timeout=10)
                if res.status_code in [200, 204]:
                    sent += 1
            if sent > 0:
                ok_msg = f"Discord par {sent} message bhej diye gaye!"
                record_usage("PUBLIC DISCORD", f"Sent ({sent})")
            else:
                err_msg = "Discord Error: Sahi Webhook URL ya message daalein."
        except Exception as e:
            err_msg = f"Error: {str(e)}"
    return render_template_string(SUBPAGE_HTML, title="PUBLIC DISCORD SERVER", desc="Send via Your Webhook or .txt File", placeholder1="Paste Your Discord Webhook URL...", placeholder2="Type message...", show_textarea=True, btn_text="SEND MESSAGE", ok_msg=ok_msg, err_msg=err_msg)

@app.route('/post', methods=['GET', 'POST'])
def post():
    ok_msg, err_msg = None, None
    if request.method == 'POST':
        creds = request.form.get('input_key', '').strip()
        message = request.form.get('input_data', '').strip()
        txt_file = request.files.get('txt_file')
        lines = []
        if txt_file and txt_file.filename.endswith('.txt'):
            lines = [l.strip() for l in txt_file.read().decode('utf-8', errors='ignore').splitlines() if l.strip()][:10]
        elif message:
            lines = [message]
        if ':' not in creds:
            err_msg = "Format galat hai! Aise likhein: BOT_TOKEN:CHAT_ID"
        else:
            bot_token, chat_id = creds.rsplit(':', 1)
            tg_url = f"https://telegram.org{bot_token}/sendMessage"
            sent = 0
            for line in lines:
                res = requests.post(tg_url, json={"chat_id": chat_id, "text": line}, timeout=10)
                if res.json().get("ok"):
                    sent += 1
            if sent > 0:
                ok_msg = f"Telegram par {sent} post bhej diye gaye!"
                record_usage("PUBLIC TELEGRAM", f"Sent ({sent})")
            else:
                err_msg = "Telegram Error: Invalid Token ya Chat ID."
    return render_template_string(SUBPAGE_HTML, title="PUBLIC TELEGRAM SERVER", desc="Format: BOT_TOKEN:CHAT_ID", placeholder1="Enter BOT_TOKEN:CHAT_ID", placeholder2="Enter Post Message...", show_textarea=True, btn_text="SEND TELEGRAM POST", ok_msg=ok_msg, err_msg=err_msg)

@app.route('/checker', methods=['GET', 'POST'])
def checker():
    ok_msg, err_msg = None, None
    if request.method == 'POST':
        target_url = request.form.get('input_key', '').strip()
        if not target_url.startswith(('http://', 'https://')):
            target_url = 'https://' + target_url
        try:
            res = requests.get(target_url, timeout=8)
            ok_msg = f"LIVE & ONLINE! Status Code: {res.status_code}"
            record_usage("PUBLIC URL CHECKER", f"Online ({res.status_code})")
        except Exception:
            err_msg = "OFFLINE / UNREACHABLE"
            record_usage("PUBLIC URL CHECKER", "Offline")
    return render_template_string(SUBPAGE_HTML, title="PUBLIC URL CHECKER", desc="Check Any Website Status", placeholder1="Enter Website URL...", placeholder2="", show_textarea=False, btn_text="CHECK STATUS", ok_msg=ok_msg, err_msg=err_msg)

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    err_msg = None
    if request.method == 'POST':
        if request.form.get('action') == 'clear' and session.get('admin_logged_in'):
            PUBLIC_USAGE_LOGS.clear()
        else:
            if request.form.get('password', '') == ADMIN_PASSWORD:
                session['admin_logged_in'] = True
            else:
                err_msg = "Galat Password!"
    return render_template_string(ADMIN_HTML, logged_in=session.get('admin_logged_in', False), logs=PUBLIC_USAGE_LOGS, err_msg=err_msg)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 0))
    app.run(host='0.0.0.0', port=port, threaded=True)
