import requests, socketio
import crypto  # Gọi file crypto.py của bạn bà

URL = "http://localhost:5000"
sio = socketio.Client()

# 1. Khởi tạo khóa từ file crypto.py (p=23, g=5 như bạn bà viết)
p, g, private_key, public_key = crypto.generate_dh()

@sio.on('receive_msg')
def on_msg(data):
    # Lấy khóa công khai của người gửi
    res = requests.get(f"{URL}/get_key/{data['sender_id']}").json()
    # Tính khóa chung shared_key
    shared = crypto.compute_shared(res['public'], private_key, p)
    # Chuyển sang key AES 16 bytes
    aes_key = crypto.get_key(str(shared))
    # Giải mã (Dùng eval vì ciphertext được gửi dưới dạng string của bytes)
    plain = crypto.decrypt(eval(data['content']), aes_key)
    print(f"\n[{data['sender_id']}]: {plain}\nBan: ", end="")

# Nhập tên và kết nối
my_id = input("Ten ban: "); peer_id = input("Chat voi ai: ")
requests.post(f"{URL}/upload_key", json={"user_id": my_id, "public": public_key, "p": p})
sio.connect(URL); sio.emit('join', {'user_id': my_id})

while True:
    msg = input("Ban: ")
    res = requests.get(f"{URL}/get_key/{peer_id}").json()
    if 'public' in res:
        shared = crypto.compute_shared(res['public'], private_key, p)
        aes_key = crypto.get_key(str(shared))
        # Mã hóa tin nhắn
        enc_msg = crypto.encrypt(msg, aes_key)
        sio.emit('send_msg', {'sender_id': my_id, 'receiver_id': peer_id, 'content': str(enc_msg)})