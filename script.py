import os
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import tensorflow as tf
import numpy as np
import string
import base64
from io import BytesIO
from PIL import Image

CHARSET = string.ascii_lowercase + string.digits
IDX_TO_CHAR = {i: c for i, c in enumerate(CHARSET)}

_model = None

def _load_model():
    global _model
    if _model is None:
        import os
        model_path = os.path.join(os.path.dirname(__file__), "captcha_cnn_CAE.keras")
        _model = tf.keras.models.load_model(model_path)
    return _model

def predict_captcha(image_b64: str) -> str:
    img_bytes = base64.b64decode(image_b64)
    img = Image.open(BytesIO(img_bytes)).convert("RGB")
    
    img_tensor = tf.constant(np.array(img), dtype=tf.float32)
    img_tensor = tf.image.resize(img_tensor, [48, 224])
    img_tensor = img_tensor / 255.0
    
    mean = tf.constant([0.485, 0.456, 0.406])
    std  = tf.constant([0.229, 0.224, 0.225])
    img_tensor = (img_tensor - mean) / std
    img_tensor = tf.expand_dims(img_tensor, 0)
    
    model = _load_model()
    pred = model(img_tensor, training=False)
    indices = tf.argmax(pred, axis=-1).numpy()[0]
    
    return "".join(IDX_TO_CHAR[j] for j in indices)

if __name__ == "__main__":

    img_path = os.path.join(os.path.dirname(__file__), "captcha.png")
    
    with open(img_path, "rb") as f:
        image_b64 = base64.b64encode(f.read()).decode("utf-8")
    
    result = predict_captcha(image_b64)
    print(f"{result}")