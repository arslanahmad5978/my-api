from flask import Flask, request, jsonify
import yt_dlp

app = Flask(__name__)

@app.route('/get_link', methods=['GET'])
def get_link():
    video_url = request.args.get('url')
    if not video_url:
        return jsonify({"error": "No URL provided"}), 400

    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'quiet': True,
        'noplaylist': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=False)
            # HD Link nikaalne ka jugaar
            download_url = info.get('url') or info.get('entries')[0].get('url')
            return jsonify({
                "title": info.get('title'),
                "download_url": download_url,
                "thumbnail": info.get('thumbnail')
            })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)