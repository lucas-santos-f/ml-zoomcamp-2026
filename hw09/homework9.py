from io import BytesIO
from urllib import request

import numpy as np
import onnxruntime as ort
from PIL import Image

SAMPLE_URL = "https://habrastorage.org/webt/yf/_d/ok/yf_dokzqy3vcritme8ggnzqlvwa.jpeg"


def download_image(url):
    with request.urlopen(url, timeout=30) as response:
        return Image.open(BytesIO(response.read())).convert("RGB")


def prepare_image(image):
    image = image.resize((200, 200), Image.Resampling.BILINEAR)
    array = np.asarray(image, dtype=np.float32) / 255.0
    array = (array - np.array([0.485, 0.456, 0.406], dtype=np.float32)) / np.array(
        [0.229, 0.224, 0.225], dtype=np.float32
    )
    return np.transpose(array, (2, 0, 1))[None, ...]


session = ort.InferenceSession("hair_classifier_v1.onnx", providers=["CPUExecutionProvider"])

for i in session.get_inputs():
    print("input:", i.name, i.shape, i.type)
for o in session.get_outputs():
    print("output:", o.name, o.shape, o.type)

x = prepare_image(download_image(SAMPLE_URL))
print("q2 shape:", x.shape)
print("q3 first R value:", round(float(x[0, 0, 0, 0]), 3))

pred = session.run(["output"], {"input": x})[0]
print("q4 probability:", round(float(pred.ravel()[0]), 3))
