from flask import Flask, render_template, request
import boto3
import base64
import uuid

from PIL import Image, ImageDraw
from io import BytesIO

app = Flask(__name__)

rekognition = boto3.client(
    'rekognition',
    region_name='ap-south-1'
)

emotion_emojis = {
    "HAPPY": "😄",
    "SAD": "😢",
    "ANGRY": "😠",
    "CONFUSED": "😕",
    "SURPRISED": "😲",
    "CALM": "😌",
    "FEAR": "😨",
    "DISGUSTED": "🤢"
}


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/detect', methods=['POST'])
def detect_emotion():

    image = request.files['image']

    image_bytes = image.read()

    response = rekognition.detect_faces(
        Image={'Bytes': image_bytes},
        Attributes=['ALL']
    )

    img = Image.open(BytesIO(image_bytes))

    draw = ImageDraw.Draw(img)

    face_results = []

    width, height = img.size

    for face in response['FaceDetails']:

        box = face['BoundingBox']

        left = width * box['Left']
        top = height * box['Top']
        right = left + (width * box['Width'])
        bottom = top + (height * box['Height'])

        draw.rectangle(
            [(left, top), (right, bottom)],
            outline='red',
            width=4
        )

        emotions = face['Emotions']

        top_emotion = max(
            emotions,
            key=lambda x: x['Confidence']
        )

        emotion = top_emotion['Type']

        confidence = round(
            top_emotion['Confidence'],
            2
        )

        draw.text(
            (left, top - 20),
            f"{emotion} ({confidence}%)",
            fill='red'
        )

        face_results.append({
            'emotion': emotion,
            'confidence': confidence
        })

    filename = f"{uuid.uuid4()}.jpg"

    result_path = f"static/results/{filename}"

    img.save(result_path)

    return render_template(
        'result.html',
        results=face_results,
        image_file=filename
    )


@app.route('/live-detect', methods=['POST'])
def live_detect():

    data = request.json['image']

    encoded_data = data.split(',')[1]

    image_bytes = base64.b64decode(encoded_data)

    response = rekognition.detect_faces(
        Image={'Bytes': image_bytes},
        Attributes=['ALL']
    )

    face_results = []

    for face in response['FaceDetails']:

        emotions = face['Emotions']

        top_emotion = max(
            emotions,
            key=lambda x: x['Confidence']
        )

        box = face['BoundingBox']

        face_results.append({

            'emotion': top_emotion['Type'],

            'confidence': round(
                top_emotion['Confidence'],
                2
            ),

            'box': {
                'Left': box['Left'],
                'Top': box['Top'],
                'Width': box['Width'],
                'Height': box['Height']
            }

        })

    return {
        'faces': face_results
    }
def live_detect():

    data = request.json['image']

    encoded_data = data.split(',')[1]

    image_bytes = base64.b64decode(encoded_data)

    response = rekognition.detect_faces(
        Image={'Bytes': image_bytes},
        Attributes=['ALL']
    )

    emotions = response['FaceDetails'][0]['Emotions']

    top_emotion = max(
        emotions,
        key=lambda x: x['Confidence']
    )

    return {
        'emotion': top_emotion['Type'],
        'confidence': round(
            top_emotion['Confidence'],
            2
        )
    }


if __name__ == '__main__':
    app.run(debug=True)