def get_reward(points):
    if points >= 500:
        return "🏆 Nhà bảo vệ Trái Đất được nhận 100K tiền mặt"
    elif points >= 200:
        return "🥈 Chiến binh Xanh còn 1 chút nữa để nhận quà"
    elif points >= 100:
        return "🥉 Người yêu môi trường sắp nhận được quà rồi"
    else:
        return "🌱 Tân binh cố gắng để nhận quà nhé!"
