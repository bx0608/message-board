import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 初始化数据库（自动建表）
def init_db():
    conn = sqlite3.connect('message.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS messages
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  nickname TEXT NOT NULL,
                  content TEXT NOT NULL,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

# 首页：显示所有留言 + 发布表单
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nickname = request.form['nickname']
        content = request.form['content']
        if nickname and content:
            conn = sqlite3.connect('message.db')
            c = conn.cursor()
            c.execute("INSERT INTO messages (nickname, content) VALUES (?, ?)",
                      (nickname, content))
            conn.commit()
            conn.close()
        return redirect(url_for('index'))

    # 获取所有留言（按时间倒序）
    conn = sqlite3.connect('message.db')
    c = conn.cursor()
    c.execute("SELECT id, nickname, content, created_at FROM messages ORDER BY created_at DESC")
    messages = c.fetchall()
    conn.close()
    return render_template('index.html', messages=messages)

# 删除留言
@app.route('/delete/<int:msg_id>')
def delete(msg_id):
    conn = sqlite3.connect('message.db')
    c = conn.cursor()
    c.execute("DELETE FROM messages WHERE id = ?", (msg_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)