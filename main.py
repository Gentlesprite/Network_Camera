# coding=UTF-8
# Author:Gentlesprite
# Software:PyCharm
# Time:2025/8/4 14:20
# File:main.py
from flask import Flask, Response
import cv2

app = Flask(__name__)

# 初始化摄像头
camera = cv2.VideoCapture(0)  # 0 表示默认摄像头


def generate_frames():
    while True:
        # 读取摄像头帧
        success, frame = camera.read()
        if not success:
            break
        else:
            # 将帧转换为JPEG格式
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()

            # 使用生成器函数返回帧数据
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


@app.route('/')
def index():
    # 返回HTML页面
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>摄像头直播</title>
    </head>
    <body>
        <h1>摄像头直播</h1>
        <img src="/video_feed" width="640" height="480">
    </body>
    </html>
    """


@app.route('/video_feed')
def video_feed():
    # 返回视频流响应
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
