from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template(
        'index.html',
        title='智慧校園管理系統',
        description='提供學生與老師進行課程管理與公告查詢的平台。'
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)