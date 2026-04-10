from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

# Load all mp3 files dynamically
@app.route('/')
def index():
    songs_path = os.path.join(app.static_folder, 'songs')
    songs = [f for f in os.listdir(songs_path) if f.endswith('.mp3')]
    return render_template('design.html', songs=songs)

@app.route('/songs/<filename>')
def serve_song(filename):
    return send_from_directory('static/songs', filename)

if __name__ == '__main__':
    app.run(debug=True)
