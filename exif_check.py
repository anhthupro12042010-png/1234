from PIL import Image
from PIL.ExifTags import TAGS
import io

def check_exif(uploaded_file):
    try:
        image = Image.open(io.BytesIO(uploaded_file.getvalue()))
        exif_data = image._getexif()

        if exif_data is None:
            return False, "❌ Ảnh không có EXIF (ảnh mạng / screenshot)"

        exif = {}
        for tag_id, value in exif_data.items():
            tag = TAGS.get(tag_id, tag_id)
            exif[tag] = value

        if "Make" not in exif and "Model" not in exif:
            return False, "❌ Không tìm thấy thông tin camera"

        return True, "✅ Ảnh chụp từ camera – hợp lệ"

    except Exception as e:
        return False, f"❌ Lỗi đọc EXIF: {e}"


