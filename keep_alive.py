from flask import Flask
from threading import Thread

# アプリケーションのインスタンス化（アンダースコアは左右に2つずつ）
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running!"

def run():
    app.run(host="0.0.0.0", port=8080)

def keep_alive():
    # target=run のイコール指定を修正
    t = Thread(target=run)
    t.start()
