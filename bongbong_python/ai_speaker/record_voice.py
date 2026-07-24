import sounddevice as sd
import numpy as np
import wave
import requests
import cv2

sample_rate = 44100  # Samples per second
channels = 1         # Mono audio
duration = 5       # Duration of recording in seconds
audio_output = "output_audio.wav"

api_url_audio = 'http://34.81.101.73:8080/classify'
api_url_image = 'http://34.81.101.73:8080/detect'

def capture_image():

    image_output_path = "captured_image.png"

    # Open the camera
    cap = cv2.VideoCapture(0)  # 0 is typically the default camera

    # Capture a single frame
    ret, frame = cap.read()
    if ret:
        # Save the frame as a PNG file
        cv2.imwrite(image_output_path, frame)
        print(f"Image saved to {image_output_path}")
    else:
        print("Failed to capture image.")

    # Release the camera
    cap.release()
    cv2.destroyAllWindows()

    return image_output_path


while True:
    try:
        # Record audio
        print("Recording audio...")
        audio_data = sd.rec(int(sample_rate * duration), samplerate=sample_rate, channels=channels)
        sd.wait()  # Wait until recording is finished
        print("Recording finished.")

        # Save audio to file
        audio_data = (audio_data * 32767).astype(np.int16)  # Convert to 16-bit data
        with wave.open(audio_output, 'wb') as wf:
            wf.setnchannels(channels)
            wf.setsampwidth(2)  # 16-bit audio
            wf.setframerate(sample_rate)
            wf.writeframes(audio_data.tobytes())

        print(f"Audio saved to {audio_output}")

        # Send audio file to REST API
        with open(audio_output, 'rb') as f:
            files = {'voice_file': (audio_output, f, 'audio/wav')}
            response = requests.post(api_url_audio, files=files)

        # Check API response
        if response.status_code == 200:
            result = response.json()
            print("API Response:", result)

            if result['result'] == 'Highly abnormal' or result['result'] == 'Possibly abnormal':
                print('slack notification', result['result'])
                image_output_path = capture_image()

                with open(image_output_path, 'rb') as f:
                    files = {'image_file': (image_output_path, f, 'image/png')}
                    response = requests.post(api_url_image, files=files)  

        else:
            print(f"Failed to send audio: {response.status_code}, {response.text}")
    except Exception as ex:
        print('Error: ', ex)

    
