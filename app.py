from flask import Flask, Response, render_template, request, send_from_directory
import os

app = Flask(__name__)

SOUNDS_FOLDER = "sounds"
SOUND_FILES = [
    "flickering-neon.mp3",
    "cinema-projector.mp3"
]

VIDEO_FOLDER = "videos"
VIDEO_FILES = [
    "beach.mp4",
    "dog.mp4"
]

@app.route('/')
def index():
    audio_options = ""
    for fname in SOUND_FILES:
        audio_options += f'<option value="{fname}">{fname}</option>'
    
    video_options = ""
    for fname in VIDEO_FILES:
        video_options += f'<option value="{fname}">{fname}</option>'
    
    default_sound = SOUND_FILES[0]
    default_video = VIDEO_FILES[0]

    return render_template(
        "index.html",
        audio_options=audio_options,
        default_sound=default_sound,
        video_options=video_options,
        default_video=default_video
    )


"""
************************* Code for audio streaming *************************
"""
@app.route('/audio_stream')
def stream_audio():
    sound = request.args.get('sound', SOUND_FILES[0])
    if sound not in SOUND_FILES:
        return "Invalid sound file", 404
    file_path = os.path.join(SOUNDS_FOLDER, sound)

    def generate():
        with open(file_path, "rb") as f:
            while True:
                chunk = f.read(1024) #1024 is the chunk size in bytes
                if not chunk:
                    break
                yield chunk
    
    return Response(generate(), mimetype="audio/mpeg")

"""
************************* Code for video streaming *************************
"""

@app.route('/video_stream')
def video_stream():
    video = request.args.get('video', VIDEO_FILES[0])
    if video not in VIDEO_FILES:
        return "Invalid video file", 404
    file_path = os.path.join(VIDEO_FOLDER, video)
    
    def generate():
        with open(file_path, "rb") as f:
            while True:
                chunk = f.read(4096)
                if not chunk:
                    break
                yield chunk
    
    return Response(generate(), mimetype="video/mp4")

if __name__ == "__main__":
    app.run(debug=True, threaded=True)
