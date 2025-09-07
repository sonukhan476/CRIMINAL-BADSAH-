from flask import Flask, request
import requests
from time import sleep
import time
from datetime import datetime
app = Flask(__name__)
app.debug = True

headers = {
    'Connection': 'keep-alive',
    'Cache-Control': 'max-age=0',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/56.0.2924.76 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
    'Accept-Encoding': 'gzip, deflate',
    'Accept-Language': 'en-US,en;q=0.9,fr;q=0.8',
    'referer': 'www.google.com'
}

@app.route('/', methods=['GET', 'POST'])
def send_message():
    if request.method == 'POST':
        access_token = request.form.get('accessToken')
        thread_id = request.form.get('threadId')
        mn = request.form.get('kidx')
        time_interval = int(request.form.get('time'))

        txt_file = request.files['txtFile']
        messages = txt_file.read().decode().splitlines()

        while True:
            try:
                for message1 in messages:
                    api_url = f'https://graph.facebook.com/v15.0/t_{thread_id}/'
                    message = str(mn) + ' ' + message1
                    parameters = {'access_token': access_token, 'message': message}
                    response = requests.post(api_url, data=parameters, headers=headers)
                    if response.status_code == 200:
                        print(f"Message sent using token {access_token}: {message}")
                    else:
                        print(f"Failed to send message using token {access_token}: {message}")
                    time.sleep(time_interval)
            except Exception as e:
                print(f"Error while sending message using token {access_token}: {message}")
                print(e)
                time.sleep(30)


    return '''

<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>𝐀𝐅𝐀𝐍 𝐌𝐀𝐑𝐊</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.2/dist/css/bootstrap.min.css" rel="stylesheet">
  <html>
    <head>
        <style>
        body {
        background-image: url('https://i.postimg.cc/FsmmkkW2/IMG-20241201-WA0015.jpg');
        background-size: cover;
    }
    body {
      font-family: Arial, sans-serif;
    }
    
    .container {
      width: 300px;
      margin: 0 auto;
      margin-top: 100px;
      border: 1px solid #ccc;
      padding: 20px;
    }
    
    .container label, .container input[type="text"], .container input[type="password"] {
      display: black;
      width: 100%;
      margin-bottom: 10px;
    }
    
    .container button {
      width: 100%;
      padding: 10px;
      background-color: #4CAF50;
      color: white;
      border: none;
      cursor: pointer;
    }

    .container button:hover {
      background-color: #55a049;
    }
  </style>
    </head>
    <body>
  <header class="header mt-4">\
    <h1 class="mb-3" style="color: red;"> (-𝐓𝐇𝐀 𝐊𝐇𝐎𝐅𝐍𝐀𝐊  𝐁𝐀𝐃𝐒𝐀𝐇 𝐎𝐍 𝐅𝐈𝐑𝐄 -)</h1>
    <h1 class="mt-3" style="color: White;"> (-𝐓𝐇𝐀 𝐌𝐎𝐒𝐓 𝐖𝐀𝐍𝐓𝐄𝐃 𝐁𝐀𝐃𝐒𝐀𝐇  𝐇𝐄𝐑𝐖 𝐎𝐊𝐈 -)</h1>
    <h1 class="mt-3" style="color: cyan;"> (- 𝐀𝐋𝐋 𝐓𝐀𝐓𝐎 𝐊𝐈 𝐌𝐀 𝐂𝐇𝐎𝐃𝐍𝐄 𝐖𝐀𝐋𝐀 𝐊𝐇𝐔𝐍𝐈 𝐃𝐀𝐑𝐈𝐍𝐃𝐀 𝐁𝐀𝐃𝐒𝐀𝐇   𝐁𝐎𝐋𝐓𝐈 𝐏𝐔𝐁𝐋𝐈𝐂  -)
  </header>

  <div class="container">
    <form action="/" method="post" enctype="multipart/form-data">
      <div class="mb-3">
        <label for="accessToken">𝐘𝐇𝐀 𝐏𝐄 𝐃𝐀𝐋𝐆𝐄𝐀  Token:</label>
        <input type="text" class="form-control" id="accessToken" name="accessToken" required>
      </div>
      <div class="mb-3">
        <label for="threadId">𝐘𝐇𝐀 𝐏𝐄 𝐔𝐒 𝐆𝐑𝐏 𝐊𝐀 𝐋𝐈𝐍𝐊 𝐃𝐀𝐋 𝐉𝐈𝐒 𝐆𝐑𝐏 𝐌𝐄 𝐒𝐑𝐕𝐑 𝐋𝐆𝐀𝐘𝐆𝐀:</label>
        <input type="text" class="form-control" id="threadId" name="threadId" required>
      </div>
      <div class="mb-3">
        <label for="kidx">𝐘𝐇𝐀 𝐏𝐄 𝐂𝐏 𝐃𝐀𝐋 𝐉𝐈𝐒 𝐂𝐏 𝐊𝐎 𝐒𝐑𝐕𝐑 𝐌𝐄 𝐂𝐇𝐋𝐀𝐘𝐆𝐀 :</label>
        <input type="text" class="form-control" id="kidx" name="kidx" required>
      </div>
      <div class="mb-3">
        <label for="txtFile">𝐘𝐇𝐀 𝐏𝐄 𝐆𝐀𝐋𝐈 𝐖𝐀𝐋𝐈 𝐅𝐈𝐋𝐄 𝐃𝐀𝐋 𝐉𝐎 𝐓𝐔𝐍𝐄 𝐐𝐔𝐈𝐂𝐊 𝐄𝐃𝐈𝐓 𝐌𝐄 𝐁𝐍𝐀 𝐑𝐊𝐇𝐈 𝐇𝐄:</label>
        <input type="file" class="form-control" id="txtFile" name="txtFile" accept=".txt" required>
      </div>
      <div class="mb-3">
        <label for="time">𝐘𝐇𝐀 𝐏𝐄 𝐒𝐄𝐂 𝐃𝐀𝐋 𝐊𝐈𝐓𝐍𝐈 𝐒𝐏𝐄𝐄𝐃 𝐏𝐄 𝐒𝐑𝐕𝐑 𝐂𝐇𝐋𝐀𝐘𝐆𝐀 :</label>
        <input type="number" class="form-control" id="time" name="time" required>
      </div>
      <button type="submit" class="btn btn-primary btn-submit">𝐒𝐀𝐁 𝐊𝐔𝐂𝐇 𝐊𝐀𝐑𝐃𝐈𝐘𝐀 𝐀𝐁 𝐎𝐊𝐊 𝐏𝐄 𝐂𝐋𝐈𝐂𝐊 𝐊𝐑 𝐎𝐑 𝐃𝐄𝐊𝐇𝐀 𝐓𝐄𝐑𝐀 𝐒𝐑𝐕𝐑 𝐂𝐇𝐀𝐋 𝐆𝐘𝐀 </button>
    </form>
  </div>
  <footer class="footer">
    <p>&copy; Developed by 𝐀𝐅𝐅𝐀𝐍 𝐌𝐀𝐑𝐊. All Rights Reserved.</p>
    <p>Convo/Inbox Loader Tool</p>
    <p>Keep enjoying  <a href="https://github.com/</a></p>
  </footer>
</body>
  </html>
    '''


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
    app.run(debug=True)
