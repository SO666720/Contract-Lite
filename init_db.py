import sqlite3

# 1. 连接到数据库（如果没有这个文件，它会自动创建一个叫 contract.db 的文件）
conn = sqlite3.connect('contract.db')
cursor = conn.cursor()

# 2. 读取 schema.sql 文件里的建表语句并执行
with open('schema.sql', 'r', encoding='utf-8') as f:
    cursor.executescript(f.read())

# 3. 插入几条初始数据
# 先清空一下，防止重复运行导致数据重复
cursor.execute('DELETE FROM contracts')
cursor.execute("INSERT INTO contracts (title, party_a, status) VALUES ('场地借用协议', '动漫社', '已归档')")
cursor.execute("INSERT INTO contracts (title, party_a, status) VALUES ('赞助合作合同', '外联部', '审批中')")
cursor.execute("INSERT INTO contracts (title, party_a, status) VALUES ('设备采购合同', '技术部', '草稿')")

# 4. 提交保存并关闭
conn.commit()
conn.close()

print("数据库建好了，初始数据也写进去了！")