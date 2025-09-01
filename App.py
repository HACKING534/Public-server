from flask import Flask
from flask_socketio import SocketIO, send

# Flask App
app = Flask(__name__)
app.config['SECRET_KEY'] = "rocky_secret"

# SocketIO
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route("/")
def home():
    return "✅ Rocky's Server is Running!"

# Handle message from Client/Admin
@socketio.on("message")
def handle_message(msg):
    print(f"📩 Received: {msg}")
    send(f"Echo from Server: {msg}", broadcast=True)

if __name__ == "__main__":
    print("🚀 Starting Server...")
    socketio.run(app, host="0.0.0.0", port=5000)
