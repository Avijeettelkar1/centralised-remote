import os
import subprocess
from flask import Flask, render_template, request, Response

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/run', methods=['POST'])
def run_script():
    host = request.form.get('host')
    port = request.form.get('port', '22')
    user = request.form.get('user')
    password = request.form.get('password')
    pubkey = request.form.get('pubkey')

    def generate_output():
        # Create a temporary file for the public key
        pubkey_path = "temp_public_key.pub"
        with open(pubkey_path, "w") as f:
            f.write(pubkey)

        env = os.environ.copy()
        env['SSH_HOST'] = host
        env['SSH_PORT'] = port
        env['SSH_USER'] = user
        env['SSH_PASSWORD'] = password
        env['SSH_PUB_KEY'] = pubkey_path
        env['PYTHONUNBUFFERED'] = '1'

        process = subprocess.Popen(
            ['python', 'main.py'],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            env=env,
            text=True,
            bufsize=1
        )

        for line in iter(process.stdout.readline, ''):
            yield f"data: {line}\n\n"
        
        process.wait()
        # cleanup
        if os.path.exists(pubkey_path):
            os.remove(pubkey_path)
            
        yield f"data: [Execution Finished: Exit Code {process.returncode}]\n\n"

    return Response(generate_output(), mimetype='text/event-stream')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
