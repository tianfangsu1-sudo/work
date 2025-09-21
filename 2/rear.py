import re
import cv2
import numpy as np
from flask import Flask, request, jsonify
from paddleocr import PaddleOCR

# 初始化 Flask
app = Flask(__name__)

# 初始化 OCR（支持方向分类 + 中文 + 英文 + 数字）
ocr = PaddleOCR(use_angle_cls=True, lang='ch')


def preprocess(img):
    """图像预处理"""
    h, w = img.shape[:2]
    img = cv2.resize(img, (int(w * 2), int(h * 2)))
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    denoised = cv2.bilateralFilter(gray, 9, 75, 75)
    th = cv2.adaptiveThreshold(
        denoised, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 11, 2
    )
    th_bgr = cv2.cvtColor(th, cv2.COLOR_GRAY2BGR)
    return th_bgr


def extract_codes(img):
    """识别图片并提取取件码"""
    proc = preprocess(img)
    result = ocr.predict(proc)

    candidates = []
    exclude_words = [':', '订单', '编号', '时间', '地址', '电话', '姓名', '寄件', '收件', '快递', '单号']

    for line in result:
        if 'rec_texts' in line and isinstance(line['rec_texts'], list):
            for rec in line['rec_texts']:
                if any(word in rec for word in exclude_words):
                    continue
                if isinstance(rec, str):
                    match = re.findall(r'[A-Za-z0-9]{1,5}(?:-[A-Za-z0-9]{1,5})+', rec)
                    if match:
                        candidates.extend(match)

    return candidates


@app.route("/ocr", methods=["POST"])
def ocr_api():
    """
    接口：识别图片取件码
    入参: multipart/form-data, key = "file"
    返回: JSON { "codes": [...] }
    """
    if "file" not in request.files:
        return jsonify({"error": "请上传图片文件，字段名为 'file'"})

    file = request.files["file"]
    img_bytes = file.read()
    np_arr = np.frombuffer(img_bytes, np.uint8)
    img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    if img is None:
        return jsonify({"error": "无法解析图片"}), 400

    codes = extract_codes(img)
    print(codes)
    return jsonify({"codes": codes if codes else []})


if __name__ == "__main__":
    # Flask 默认跑在 5000 端口
    app.run(host="0.0.0.0", port=5000, debug=True)
