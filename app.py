from flask import Flask, render_template, request, redirect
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

if __name__ == '__main__':
    app.run(debug=True)