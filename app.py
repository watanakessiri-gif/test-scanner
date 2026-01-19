from flask import Flask, render_template, request
import os

app = Flask(__name__)

# หน้าแรกของเว็บ
@app.route('/')
def index():
    return '''
    <h1>ระบบตรวจข้อสอบ (Demo)</h1>
    <form action="/upload" method="post" enctype="multipart/form-data">
        <input type="file" name="file">
        <input type="submit" value="ตรวจข้อสอบ">
    </form>
    '''

# ส่วนประมวลผลการอัปโหลด
@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return 'ไม่มีไฟล์ส่งมา'
    file = request.files['file']
    if file.filename == '':
        return 'ไม่ได้เลือกไฟล์'
    
    # ตรงนี้คือที่ที่เราจะใส่โค้ด OpenCV ในอนาคต
    return f'ได้รับไฟล์ {file.filename} เรียบร้อยแล้ว! (กำลังพัฒนาระบบตรวจ)'

if __name__ == '__main__':
    app.run(debug=True)