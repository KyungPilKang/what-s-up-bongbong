from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from pytz import timezone
import uvicorn
import model_inference
import detect_bongbong
import shutil
import os
import requests
import json


import subprocess

app = FastAPI()

current_model_id = None
current_notification_id = -1

model_dir = '/checkpoint'
notification_dir = '/notifications'
false_image_dir = '/reduced_data/FalseAlert'
image_url_base = 'http://34.81.101.73:8080/images'

def get_models():
    global current_model_id

    models = []

    for f in os.listdir(model_dir):
        f_path = os.path.join(model_dir, f)

        if os.path.isdir(f_path):
            model_id = f.split('_')[0]
            created_at = f.split('_')[1]

            checkpoint_path = ''

            for c in os.listdir(f_path):
                c_path = os.path.join(f_path, c)
                checkpoint_path = c_path

            if checkpoint_path != '':
                model = {"model_id": model_id, "created_at": created_at, "status": "available", "checkpoint_path": checkpoint_path}
                models.append(model)
                current_model_id = model_id
            else:            
                model = {"model_id": model_id, "created_at": created_at, "status": "training", "checkpoint_path": ''}
                models.append(model)

    for model in models:
        if model['model_id'] == current_model_id:
            model['status'] = 'current'

    return models

models = get_models()

# models = [
#     {"model_id": "v1.0", "created_at": "2024-11-01T12:00:00Z", "status": "available"},
#     {"model_id": "v1.1", "created_at": "2024-11-02T17:30:00Z", "status": "available"},
#     {"model_id": "v1.2", "created_at": "2024-11-03T17:30:00Z", "status": "available"},
#     {"model_id": "v1.3", "created_at": "2024-11-04T17:30:00Z", "status": "current"},
#     {"model_id": "v1.4", "created_at": "2024-11-05T17:30:00Z", "status": "running"}
# ]

def get_notification_history():
    global current_notification_id
    notification_histories = []

    for f in os.listdir(notification_dir):
        f_path = os.path.join(notification_dir, f)

        with open(f_path, 'r') as f:
            j = json.load(f)
            notification_histories.append(j)       

            if current_notification_id < int(j['notification_id']):
                current_notification_id = int(j['notification_id'])


    return notification_histories

notification_history = get_notification_history()

# notification_history = [
#     {"notification_id": "1", "timestamp": "2024-11-01T12:00:00Z", "image": "http://34.81.101.73:8080/images/1.jpg"},
#     {"notification_id": "2", "timestamp": "2024-11-02T17:30:00Z", "image": "http://34.81.101.73:8080/images/2.jpg"},
#     {"notification_id": "3", "timestamp": "2024-11-03T17:30:00Z", "image": "http://34.81.101.73:8080/images/3.jpg"},
#     {"notification_id": "4", "timestamp": "2024-11-04T17:30:00Z", "image": "http://34.81.101.73:8080/images/4.jpg"},
#     {"notification_id": "5", "timestamp": "2024-11-05T17:30:00Z", "image": "http://34.81.101.73:8080/images/5.jpg"}
# ]

image_directory = '/images'

@app.post("/images/{image_name}")
async def get_image(image_name: str):
    image_path = os.path.join(image_directory, image_name)

    if os.path.exists(image_path) == False:
        
        image_path = "/home/uos_ubdc_bigdata_2024/retriever.jpg" 

    if not os.path.exists(image_path):
        raise HTTPException(status_code=404, detail="Image not found")

    return FileResponse(image_path)


@app.get("/images/{image_name}")
async def get_image(image_name: str):
    image_path = os.path.join(image_directory, image_name)

    if os.path.exists(image_path) == False:
        
        image_path = "/home/uos_ubdc_bigdata_2024/retriever.jpg" 

    if not os.path.exists(image_path):
        raise HTTPException(status_code=404, detail="Image not found")

    return FileResponse(image_path)

@app.post("/detect")
async def detect(image_file: UploadFile):
    global current_notification_id

    dt = datetime.now(timezone('Asia/Seoul'))
    now = dt.timestamp()

    temp_file_path = f"/tmp/{now}_{image_file.filename}"
    with open(temp_file_path, "wb") as buffer:
        shutil.copyfileobj(image_file.file, buffer)

    output_filename = detect_bongbong.do_detect(temp_file_path)
    output_url = f'http://34.81.101.73:8080/images/{output_filename}'
    slack_text = f"확인요망, {output_url}"

    url = "https://hooks.slack.com/services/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"

    payload = json.dumps({
        "channel": "#abnormal-alert",
        "username": "bongbong",
        "text": slack_text,
        "icon_emoji": ":ghost:"
    })
    headers = {
    'Content-Type': 'application/json'
    }
    print(payload)

    response = requests.request("POST", url, headers=headers, data=payload)

    print(response.text)

    current_notification_id = current_notification_id+1

    notification = {}
    notification['notification_id'] = str(current_notification_id)
    notification['timestamp'] = dt.strftime('%Y%m%d-%H%M%S')
    notification['image'] = output_url

    notification_file_path = os.path.join(notification_dir, f'{current_notification_id}.json')
    with open(notification_file_path, 'w') as f:
        json.dump(notification, f)


    notification_history.append(notification)   

    return {'result': 'ok'}

@app.post("/classify")
async def classify(voice_file: UploadFile):

    now = datetime.now(timezone('Asia/Seoul')).timestamp()

    temp_file_path = f"/tmp/{now}_{voice_file.filename}"
    with open(temp_file_path, "wb") as buffer:
        shutil.copyfileobj(voice_file.file, buffer)

    checkpoint_path = ''
    for model in models:
        if model['model_id'] == current_model_id and model['status'] == 'current':
            checkpoint_path = model['checkpoint_path']
    
    print('inference:', checkpoint_path)
    class_result = model_inference.main(temp_file_path, checkpoint_path) 

    return {'result': class_result}


@app.post("/notification_history")
async def list_history():
    return notification_history

class Feedback(BaseModel):
    false_notifications: str


@app.post("/feedback")
async def feedback(feedback: Feedback):
    global notification_history
    falses = feedback.false_notifications.split(',')

    for f in falses:
        notification_file = os.path.join(notification_dir, f'{f}.json')

        with open(notification_file, 'r') as f:
            j = json.load(f)
            src_path = j['image'].replace('http://34.81.101.73:8080/images', '/images')
            dst_path = j['image'].replace('http://34.81.101.73:8080/images', false_image_dir)
            shutil.copy(src_path, dst_path)

        os.remove(notification_file)

    notification_history = get_notification_history()

    return {"responses": "ok"}

class RetrainRequest(BaseModel):
    model_id: str

@app.post("/train")
async def retrain(request: RetrainRequest):
    global models

    new_models = []

    command = "ps -ef | grep train_model.py | awk '{print $2}' | xargs kill -9"
    result = subprocess.run(command, shell=True, text=True)
    print("Command executed with return code:", result.returncode)

    for i, model in enumerate(models):
        if model['status'] == 'training':
            model_id = model['model_id']
            created_at = model['created_at']

            remove_dir = os.path.join(model_dir, f'{model_id}_{created_at}')

            if os.path.exists(remove_dir):
                os.removedirs(os.path.join(model_dir, f'{model_id}_{created_at}'))
        else:
            new_models.append(model)

    created_at = datetime.now(timezone('Asia/Seoul')).strftime('%Y%m%d-%H%M%S')
    model = {"model_id": request.model_id, "created_at": created_at, "status": "training", "checkpoint_path": ''}
    new_models.append(model)

    models=new_models

    process = subprocess.Popen(["python3", "/home/uos_ubdc_bigdata_2024/train_model.py", request.model_id, created_at])

    print('process:', process.pid)
    print("train.py is running in the background.")

    return {"responses": "ok"}

class FinishTrainRequest(BaseModel):
    model_id: str
    created_at: str
    checkpoint_path: str

@app.post("/train_finish")
async def train_finish(request: FinishTrainRequest):
    global models

    new_models = []

    for model in models:
        if model['status'] != 'training':
            new_models.append(model)
    
    model = {"model_id": request.model_id, "created_at": request.created_at, "status": "available", "checkpoint_path": request.checkpoint_path}

    new_models.append(model)

    models = new_models

    return {"responses": "ok"}

@app.post("/models")
async def list_models():
    return models

class SwitchModelRequest(BaseModel):
    version: str

@app.post("/switch_model")
async def switch_model(request: SwitchModelRequest):
    global models
    global current_model_id
    new_models = []

    for model in models:
        model_id = model['model_id']
        if request.version == model_id:
            model['status'] = 'current'
            current_model_id = model_id
        elif model['status'] != 'training':
            model['status'] = 'available'
        
        new_models.append(model)
    
    models = new_models
    
    return {"responses": "ok"}

# Main entry point
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)