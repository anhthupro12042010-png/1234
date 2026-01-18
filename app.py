import streamlit as st
from PIL import Image
from auth import login_user

from database import init_db, add_points, get_points

from ai_classifier import classify_image, map_label

from exif_check import check_exif
from rewards import get_reward

st.set_page_config(page_title="EcoTogether", page_icon="♻️", layout="centered")

st.markdown("""
<style>
/* Toàn app */
.stApp {
    background: linear-gradient(180deg, #e9f7ef 0%, #ffffff 100%);
    font-family: 'Segoe UI', sans-serif;
}

/* Card chung */
.card {
    background: white;
    padding: 1.5rem;
    border-radius: 18px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.08);
    margin-bottom: 1.2rem;
}

/* Điểm */
.card-points {
    border-left: 6px solid #2ecc71;
}

/* AI */
.card-ai {
    border-left: 6px solid #3498db;
}

/* Cảnh báo */
.card-warning {
    border-left: 6px solid #e74c3c;
}

/* Quà */
.card-reward {
    border-left: 6px solid #f1c40f;
}

/* Nút */
.stButton > button {
    background: linear-gradient(90deg, #2ecc71, #27ae60);
    color: white;
    border-radius: 12px;
    padding: 0.6rem 1.2rem;
    font-weight: 600;
    border: none;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #27ae60, #1e8449);
    color: white;
}

/* Upload */
.stFileUploader {
    background: white;
    padding: 1rem;
    border-radius: 14px;
}
</style>
""", unsafe_allow_html=True)


init_db()

st.title("♻️ EcoTogether")
st.write("Phân loại rác – Tích điểm – Đổi quà")

if "user" not in st.session_state:
    login_user()
    st.stop()

user = st.session_state.user
points = get_points(user)
st.markdown(
    f"""
    <div class="card card-points">
        <h3>🎯 Điểm hiện tại</h3>
        <h1 style="color:#2ecc71;">{points}</h1>
        <p>🎖️ {get_reward(points)}</p>
    </div>
    """,
    unsafe_allow_html=True
)


# 📊 THANH TIẾN TRÌNH ĐỔI QUÀ
REWARD_TARGET = 500
progress = min(points / REWARD_TARGET, 1.0)

st.markdown("### 🎁 Tiến trình nhận quà")
st.progress(progress)

st.caption(f"{points} / {REWARD_TARGET} điểm")

# ---- UPLOAD ẢNH / VIDEO ----
st.subheader("📤 Upload ảnh / video rác")

uploaded_image = st.file_uploader(
    "📸 Upload ảnh rác (ảnh chụp thật)",
    type=["jpg", "jpeg", "png"]
)

uploaded_video = st.file_uploader(
    "🎥 Upload video vứt rác",
    type=["mp4", "mov", "avi"]
)

# ✅ KHỞI TẠO MẶC ĐỊNH (CỰC QUAN TRỌNG)
image_valid = False

# ---- HIỂN THỊ & CHECK EXIF ----
if uploaded_image:
    st.image(uploaded_image, width=300)

    image_valid, exif_msg = check_exif(uploaded_image)
    st.info(exif_msg)

    if not image_valid:
        st.warning("⛔ Ảnh không hợp lệ → KHÔNG cộng điểm")
# 🤖 AI PHÂN LOẠI RÁC (CHỈ KHI ẢNH HỢP LỆ)
if image_valid:
    label, score = classify_image(uploaded_image)
    category = map_label(label)

    st.success(f"🤖 AI nhận dạng: {category}")
    st.caption(f"Độ tin cậy: {score:.2f}")

if uploaded_video:
    st.video(uploaded_video)

st.divider()

# ---- NÚT XÁC NHẬN (CHỐNG CỘNG ĐIỂM LẶP) ----
if st.button("✅ Xác nhận & tính điểm"):
    if image_valid and uploaded_video:
        st.success("🎉 Ảnh hợp lệ + video → +10 điểm")
        add_points(user, 10)

    elif image_valid:
        st.success("📸 Ảnh chụp thật → +1 điểm")
        add_points(user, 1)

    elif uploaded_video:
        st.success("🎥 Video hợp lệ → +5 điểm")
        add_points(user, 5)

    elif uploaded_image and not image_valid:
        st.error("❌ Ảnh không hợp lệ (ảnh mạng / screenshot) → 0 điểm")

    else:
        st.warning("⚠️ Chưa upload ảnh hoặc video")


