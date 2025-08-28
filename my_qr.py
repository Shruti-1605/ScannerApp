
import qrcode
import base64
from io import BytesIO
import webbrowser
import os
from datetime import datetime

data = "www.linkedin.com/in/shrutichouhan01"

qr = qrcode.QRCode(version=15, box_size=5, border=2)
qr.add_data(data)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")

buffered = BytesIO()
img.save(buffered, format="PNG")
img_str = base64.b64encode(buffered.getvalue()).decode()

now = datetime.now()
date_str = now.strftime("%d-%m-%y")   
time_str = now.strftime("%H:%M:%S")

html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>QR Code Generator</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f7f7f7;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }}

        .container {{
            background-color: #e9f1f7; 
            padding: 30px 50px;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.15);
            border: 4px solid blue; 
            text-align: center;
        }}

        img {{
            margin: 20px 0;
            border: 5px dashed #b0cde3;
            padding: 10px;
            background-color: #ffffff;
            border-radius: 6px;
        }}

        h1 {{
            margin-top: 0;
            color: #333;
        }}

        p {{
            margin: 8px 0;
            font-size: 14px;
            color: #444;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Generated QR Code</h1>
        <img src="data:image/png;base64,{img_str}" alt="QR Code" />
        <p><strong>Data encoded:</strong> {data}</p>
        <p><strong>Date:</strong> {date_str}</p>
        <p><strong>Time:</strong> {time_str}</p>
    </div>
</body>
</html>
"""

file_path = "qr_code.html"
with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_content)

webbrowser.open("file://" + os.path.abspath(file_path))
