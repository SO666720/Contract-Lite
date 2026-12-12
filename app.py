from flask import Flask, render_template, request, redirect,jsonify
import sqlite3

app = Flask(__name__)

# 1. 首页：显示合同列表
@app.route('/')
def index():
    conn = sqlite3.connect('contract.db')
    conn.row_factory = sqlite3.Row 
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contracts")
    contracts = cursor.fetchall()
    conn.close()
    return render_template('index.html', contracts=contracts)

# 2. 显示新增合同的页面
@app.route('/new')
def new_contract_page():
    return render_template('new.html')

# 3. 接收新增合同的数据，存进数据库
@app.route('/new', methods=['POST'])
def add_contract():
    title = request.form['title']
    party_a = request.form['party_a']
    status = request.form['status']
    
    conn = sqlite3.connect('contract.db')
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO contracts (title, party_a, status) VALUES (?, ?, ?)", 
        (title, party_a, status)
    )
    conn.commit()
    conn.close()
    return redirect('/')

# 4. 接收修改状态的数据，更新数据库
@app.route('/update_status/<int:contract_id>', methods=['POST'])
def update_status(contract_id):
    new_status = request.form['new_status']
    conn = sqlite3.connect('contract.db')
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE contracts SET status = ? WHERE id = ?", 
        (new_status, contract_id)
    )
    conn.commit()
    conn.close()
    return redirect('/')
from openai import OpenAI

# ⚠️ 把下面引号里的内容，换成你刚刚复制的那一长串 sk- 开头的 API Key
API_KEY = "sk-c5ea2b880aa24bc8b555f83f7c1f48a6"

@app.route('/ai_check/<int:contract_id>')
def ai_check(contract_id):
    # 1. 去数据库找这条合同
    conn = sqlite3.connect('contract.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contracts WHERE id = ?", (contract_id,))
    contract = cursor.fetchone()
    conn.close()
    
    if not contract:
        return "找不到这个合同"

    # 2. 组装要发给大模型的文字
    contract_text = f"合同标题：{contract['title']}\n甲方：{contract['party_a']}\n当前状态：{contract['status']}\n（这里假装有很多合同条款内容...）"

    # 3. 呼叫真正的 DeepSeek AI
    client = OpenAI(api_key=API_KEY, base_url="https://api.deepseek.com")
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "你是一个专业的合同审查律师。请指出这份合同的潜在风险，用大白话解释，字数在100字以内。"},
            {"role": "user", "content": contract_text}
        ]
    )
    
    # 4. 拿到 AI 的回答
    ai_reply = response.choices[0].message.content
    
    # 5. 在网页上展示出来
    return f"""
    <div style="max-width: 600px; margin: 50px auto; font-family: sans-serif; line-height: 1.6;">
        <h2 style="color: #333;">合同编号 {contract_id} 审查结果：</h2>
        <p><b>合同标题：</b>{contract['title']}</p >
        <hr>
        <h3 style="color: #d9534f;">🤖 AI 律师意见：</h3>
        <p style="font-size: 18px; background: #f9f9f9; padding: 15px; border-radius: 5px;">{ai_reply}</p >
        <br>
        <a href=" " style="display:inline-block; padding:10px 15px; background:#007BFF; color:white; text-decoration:none; border-radius:5px;">返回首页</a >
    </div>
    """
if __name__ == '__main__':
    app.run(debug=True)