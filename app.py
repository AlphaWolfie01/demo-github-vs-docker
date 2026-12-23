import platform
import socket
from flask import Flask
import pyfiglet

app = Flask(__name__)

@app.route("/")
def home():
    banner = pyfiglet.figlet_format("HELLO DOCKER!")
    return f"""
    <pre style="font-size:16px; background:#111; color:#0f0; padding:20px;">
{banner}
Mesin / Container : {socket.gethostname()}
Versi Python      : {platform.python_version()}
Status            : Jalan mulus!
    </pre>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
