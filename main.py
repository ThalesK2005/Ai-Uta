from flask import Flask, request, send_file, render_template
import yt_dlp
import os
import uuid
import io

app = Flask(__name__)
os.makedirs('uploads', exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def mp3_convert():

    url = request.form.get('url')
    formato = request.form.get('format')

    id_unico = uuid.uuid4().hex

   
    opts = {
        'outtmpl': f'uploads/{id_unico}.%(ext)s', 
        'quiet': True
    }
    
    
    if formato == 'mp3':
        opts.update({
            'format': 'bestaudio/best', 
            'postprocessors': [{
                'key': 'FFmpegExtractAudio', 
                'preferredcodec': 'mp3'
            }]
        })
        arquivo_final = f"uploads/{id_unico}.mp3"
        
    
    else:
        opts.update({
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
        })
        arquivo_final = f"uploads/{id_unico}.mp4"


        
    with yt_dlp.YoutubeDL(opts) as ydl: 
        ydl.download([url])

  
    with open(arquivo_final, 'rb') as f:
        arquivo_na_memoria = io.BytesIO(f.read())
    
   
    os.remove(arquivo_final)



    return send_file(
        arquivo_na_memoria, 
        as_attachment=True, 
        download_name=f"{id_unico}.{formato}"
    )

# Liga o servidor
if __name__ == '__main__': 
    app.run(debug=True)






