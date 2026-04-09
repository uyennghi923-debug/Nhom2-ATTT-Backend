from flask import Flask, request, jsonify
from flask_socketio import SocketIO, emit, join_room

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

# Nơi lưu trữ khóa công khai của mọi người
database_keys = {} 

@app.route('/upload_key', methods=['POST'])
def upload():
    data = request.json
    # Lưu khóa công khai và số p của người dùng vào bộ nhớ
    database_keys[data['user_id']] = {"public": data['public'], "p": data['p']}
    print(f"\n[SERVER] Đã nhận khóa từ: {data['user_id']}")
    return jsonify({"status": "ok"}), 200

@app.route('/get_key/<uid>', methods=['GET'])
def get(uid):
    # Trả về khóa của người mà mình muốn chat cùng
    return jsonify(database_keys.get(uid, {})), 200

@socketio.on('join')
def on_join(data):
    join_room(data['user_id'])
    print(f"[SERVER] {data['user_id']} đã vào phòng chat.")

@socketio.on('send_msg')
def on_msg(data):
    # Chuyển tiếp tin nhắn đã mã hóa đến người nhận
    emit('receive_msg', data, room=data['receiver_id'])

if __name__ == '__main__':
    print("--- SERVER BE ĐANG CHẠY ---")
    socketio.run(app, host='0.0.0.0', port=5000)