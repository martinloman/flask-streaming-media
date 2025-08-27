
# Flask Streaming Media Demo

This Flask app streams audio and video files to a web client. Users can select which sound or video to play from dropdown menus.

## How to use

1. Install dependencies using `requirements.txt`:
   ```cmd
   pip install -r requirements.txt
   ```
   or
   ```cmd
   py -m pip install -r requirements.txt
   ```
2. Run the server:
   ```cmd
   python app.py
   ```

   or
   ```cmd
   py app.py
   ```
3. Open your browser and go to [http://127.0.0.1:5000](http://127.0.0.1:5000)

You will see a webpage with audio and video players, each with a dropdown to select the file to stream.

---

**Note:**
- You can change the list of available files by editing the `SOUND_FILES` and `VIDEO_FILES` lists in `app.py`.
- Supported formats: MP3 for audio, MP4 for video.
