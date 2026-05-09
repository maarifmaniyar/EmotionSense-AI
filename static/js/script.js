const imageUpload = document.getElementById('image-upload');
const previewImage = document.getElementById('preview-image');

imageUpload.addEventListener('change', function () {

    const file = this.files[0];

    if (file) {

        const reader = new FileReader();

        previewImage.style.display = 'block';

        reader.onload = function (e) {

            previewImage.src = e.target.result;

        };

        reader.readAsDataURL(file);

    }

});


// ==============================
// CAMERA + LIVE DETECTION
// ==============================

const webcam = document.getElementById('webcam');
const canvas = document.getElementById('canvas');
const overlay = document.getElementById('overlay');

const overlayCtx = overlay.getContext('2d');

const captureBtn = document.getElementById('capture-btn');
const liveResult = document.getElementById('live-result');


// START WEBCAM

async function startWebcam() {

    try {

        const stream = await navigator.mediaDevices.getUserMedia({

            video: true,
            audio: false

        });

        webcam.srcObject = stream;

        webcam.onloadedmetadata = () => {

            webcam.play();

        };

    } catch (error) {

        console.error(error);

        alert('Camera permission blocked.');

    }

}

startWebcam();


// LIVE DETECTION

let detecting = false;


captureBtn.addEventListener('click', () => {

    detecting = !detecting;

    if (detecting) {

        captureBtn.innerText = 'Stop Live Detection';

        startLiveDetection();

    } else {

        captureBtn.innerText = 'Start Live Detection';

    }

});


async function startLiveDetection() {

    while (detecting) {

        try {

            const context = canvas.getContext('2d');

            canvas.width = webcam.videoWidth;
            canvas.height = webcam.videoHeight;

            overlay.width = webcam.videoWidth;
            overlay.height = webcam.videoHeight;

            context.drawImage(

                webcam,
                0,
                0,
                canvas.width,
                canvas.height

            );

            const imageData = canvas.toDataURL('image/jpeg');

            const response = await fetch('/live-detect', {

                method: 'POST',

                headers: {

                    'Content-Type': 'application/json'

                },

                body: JSON.stringify({

                    image: imageData

                })

            });

            const data = await response.json();

            overlayCtx.clearRect(

                0,
                0,
                overlay.width,
                overlay.height

            );

            liveResult.innerHTML = '';

            data.faces.forEach(face => {

                const box = face.box;

                const x = box.Left * overlay.width;
                const y = box.Top * overlay.height;

                const width = box.Width * overlay.width;
                const height = box.Height * overlay.height;

                overlayCtx.strokeStyle = '#00ff88';

                overlayCtx.lineWidth = 4;

                overlayCtx.strokeRect(

                    x,
                    y,
                    width,
                    height

                );

                overlayCtx.fillStyle = '#00ff88';

                overlayCtx.font = '20px Arial';

                overlayCtx.fillText(

                    `${face.emotion} (${face.confidence}%)`,
                    x,
                    y - 10

                );

                liveResult.innerHTML += `

                    <div style="
                        margin-top:15px;
                        padding:15px;
                        background:rgba(255,255,255,0.08);
                        border-radius:15px;
                    ">

                        <h2>${face.emotion}</h2>

                        <p>
                            Confidence: ${face.confidence}%
                        </p>

                    </div>

                `;

            });

        } catch (error) {

            console.error(error);

        }

        await new Promise(resolve => setTimeout(resolve, 1500));

    }

}