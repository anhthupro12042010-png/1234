import requests
import io
from PIL import Image

API_URL = "https://api-inference.huggingface.co/models/yangy50/garbage-classification"

HEADERS = {
    # Nếu bị rate limit, tạo HuggingFace token miễn phí rồi mở dòng dưới
    # "Authorization": "Bearer HF_xxx"
}

LABEL_MAP = {
    "plastic": "♻️ Nhựa",
    "metal": "🔩 Kim loại",
    "glass": "🍾 Thủy tinh",
    "cardboard": "📦 Giấy",
    "paper": "📄 Giấy",
    "organic": "🍌 Hữu cơ"
}

def classify_image(uploaded_file):
    image = Image.open(uploaded_file).convert("RGB")

    buf = io.BytesIO()
    image.save(buf, format="JPEG")

    response = requests.post(
        API_URL,
        headers=HEADERS,
        data=buf.getvalue(),
        timeout=30
    )

    result = response.json()

    if isinstance(result, list) and len(result) > 0:
        return result[0]["label"]

    return "unknown"

def map_label(label):
    if not label:
        return "❓ Khác"

    label = label.lower()
    return LABEL_MAP.get(label, "❓ Khác")

