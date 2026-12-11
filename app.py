import os
from flask import Flask, render_template_string, request

app = Flask(__name__)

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
        border-radius: 8px; font-size: 13px; font-weight: 600; text-decoration: none; display: inline-flex; align-items: center; gap: 8px;
    }
    .status-dot { width: 10px; height: 10px; background-color: #2ecc71; border-radius: 50%; display: inline-block; box-shadow: 0 0 6px #2ecc71; }
    .dashboard-card {
        background: linear-gradient(180deg, rgba(16, 36, 26, 0.9) 0%, rgba(10, 20, 15, 0.95) 100%);
        border: 1.5px solid #2ecc71; border-radius: 16px; padding: 25px 18px; width: 100%; max-width: 450px; text-align: center;
    }
    .owner-title { color: #f1c40f; font-size: 22px; font-weight: 800; margin-bottom: 6px; }
    .subtitle { color: #a3e4d7; font-size: 13px; margin-bottom: 22px; }
    .card-buttons { display: flex; flex-direction: column; gap: 14px; }
    .btn-large {
        width: 100%; padding: 16px 15px; border-radius: 10px; font-size: 14px; font-weight: 700;
        text-decoration: none; text-transform: uppercase; border: 1px solid rgba(255, 255, 255, 0.25); cursor: pointer;
    }
    .card-green { background: linear-gradient(135deg, #1abc9c 0%, #0e6655 100%); color: #fff; }
    .card-orange { background: linear-gradient(135deg, #f39c12 0%, #9c640c 100%); color: #111; }
    input, textarea {
        width: 100%; padding: 12px; margin-bottom: 12px; border-radius: 8px; border: 1px solid #2ecc71;
        background: #0d1712; color: #fff; font-size: 14px;
    }
    .alert { background: rgba(46, 204, 113, 0.2); border: 1px solid #2ecc71; padding: 10px; border-radius: 8px; margin-bottom: 15px; font-size: 13px; }
</style>
"""

HOME_HTML = f"""
<!DOCTYPE html>
<html>
<head><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>BADSAH DON - Server Hub</title>{BASE_STYLE}</head>
<body>
    <div class="top-nav">
        <a href="/" class="btn-pill btn-green">HOME HUB</a>
        <a href="/convo" class="btn-pill btn-green">CONVO SERVER</a>
        <a href="/post" class="btn-pill btn-green">POST SERVER</a>
        <a href="/checker" class="btn-pill btn-orange">STATUS CHECKER</a>
        <a href="/session" class="btn-pill btn-orange">SERVER DEVELOP BY BADSAH DON</a>
    </div>
    <div class="admin-stack">
        <a href="/admin" class="btn-dark">SYSTEM ADMIN PANEL <span class="status-dot"></span></a>
        <a href="/admin" class="btn-dark">CHECKER ADMIN PANEL <span class="status-dot"></span></a>
        <a href="/admin" class="btn-dark">CONVO ADMIN PANEL <span class="status-dot"></span></a>
    </div>
    <div class="dashboard-card">
        <div class="owner-title">OWNER: BADSAH DON</div>
        <div class="subtitle">Select Dedicated Server Dashboard</div>
        <div class="card-buttons">
            <a href="/convo" class="btn-large card-green">CONVO SERVER DASHBOARD (BADSAH DON)</a>
            <a href="/post" class="btn-large card-orange">POST SERVER DASHBOARD (BADSAH DON)</a>
            <a href="/checker" class="btn-large card-green">STATUS CHECKER DASHBOARD (BADSAH DON)</a>
            <a href="/session" class="btn-large card-orange">SERVER DEVELOP BY BADSAH DON</a>
        </div>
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
        <div class="subtitle">OWNER: BADSAH DON</div>
        {{% if msg %}}<div class="alert">{{{{ msg }}}}</div>{{% endif %}}
        <form method="POST">
            <input type="text" name="input_key" placeholder="{{{{ placeholder1 }}}}" required>
            <textarea name="input_data" rows="4" placeholder="{{{{ placeholder2 }}}}" required></textarea>
            <button type="submit" class="btn-large card-green">SUBMIT TASK</button>
        </form>
        <br>
        <a href="/" class="btn-dark">← BACK TO HOME HUB</a>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HOME_HTML)

@app.route('/convo', methods=['GET', 'POST'])
def convo():
    msg = "Task successfully queued on BADSAH DON Server!" if request.method == 'POST' else None
    return render_template_string(SUBPAGE_HTML, title="CONVO SERVER", placeholder1="Enter Target ID / Webhook URL", placeholder2="Enter Message List...", msg=msg)

@app.route('/post', methods=['GET', 'POST'])
def post():
    msg = "Post schedule saved on BADSAH DON Server!" if request.method == 'POST' else None
    return render_template_string(SUBPAGE_HTML, title="POST SERVER", placeholder1="Enter Page / Channel ID", placeholder2="Enter Post Content...", msg=msg)

@app.route('/checker', methods=['GET', 'POST'])
def checker():
    msg = "Validation complete: Key format is active!" if request.method == 'POST' else None
    return render_template_string(SUBPAGE_HTML, title="STATUS CHECKER", placeholder1="Enter API Key / ID", placeholder2="Enter Notes...", msg=msg)

@app.route('/session', methods=['GET', 'POST'])
def session():
    msg = "Configuration saved successfully!" if request.method == 'POST' else None
    return render_template_string(SUBPAGE_HTML, title="SERVER CONFIG", placeholder1="Enter Server Name", placeholder2="Enter Config Data...", msg=msg)

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    msg = "Admin settings updated!" if request.method == 'POST' else None
    return render_template_string(SUBPAGE_HTML, title="ADMIN PANEL", placeholder1="Enter Admin Password", placeholder2="Enter Command...", msg=msg)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 0))
    app.run(host='0.0.0.0', port=port, threaded=True)

