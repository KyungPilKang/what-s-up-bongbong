import os
import numpy as np
import torch
from transformers import Wav2Vec2Processor, Wav2Vec2ForSequenceClassification, Trainer, TrainingArguments
from datasets import Dataset, Audio
from transformers import DataCollatorWithPadding
from datetime import datetime
from pytz import timezone
import sys
import requests
import json

data_dir = '/reduced_data'
checkpoint_dir = '/checkpoint'
log_dir = '/logs'

def do_train(version, created_at):

    checkpoint_path = os.path.join(checkpoint_dir, f'{version}_{created_at}')
    os.makedirs(checkpoint_path, exist_ok=True)
    log_path = os.path.join(log_dir, f'{version}_{created_at}')

    label_mapping = {
        f'{data_dir}/전기사고': 'Possibly abnormal',
        f'{data_dir}/붕괴사고': 'Possibly abnormal',
        f'{data_dir}/화재': 'Possibly abnormal',
        f'{data_dir}/생활소음/7.동물/14.개':  "Highly abnormal",
        f'{data_dir}/생활소음/7.동물/15.고양이':  "Highly abnormal",
        f'{data_dir}/kaggle/cats_dogs/train/cat':  "Highly abnormal",
        f'{data_dir}/kaggle/cats_dogs/train/dog':  "Highly abnormal",
        f'{data_dir}/생활소음/5.충격/10.발소리': 'Normal',
        f'{data_dir}/생활소음/5.충격/11.가구소리': 'Normal',
        f'{data_dir}/생활소음/6.가전/12.청소기': 'Normal',
        f'{data_dir}/생활소음/6.가전/13.세탁기': 'Normal',
        f'{data_dir}/생활소음/8.도구/16.공구':'Normal',
        f'{data_dir}/생활소음/8.도구/17.악기': 'Normal',
        f'{data_dir}/FalseAlert': 'Normal',
    }

    print('# Step 1: Function to get audio files and labels')
    def get_audio_files_and_labels(data_dir):
        audio_files = []
        labels = []
        for root, dirs, files in os.walk(data_dir):
            for f in files:
                if f.endswith(".wav"):
                    file_path = os.path.join(root, f)
                    audio_files.append(file_path)
                    labels.append(label_mapping[root])
        return audio_files, labels

    print('# Step 2: Load audio files and labels')
    audio_files, labels = get_audio_files_and_labels(data_dir)

    print('# Step 3: Create a Dataset with audio handling')
    data_dict = {'audio': audio_files, 'label': labels}
    dataset = Dataset.from_dict(data_dict)

    print('# Step 4: Encode labels')
    label_class = {'Highly abnormal': 0, 'Possibly abnormal': 1, 'Normal': 2}
    dataset = dataset.map(lambda x: {"label": label_class[x["label"]]})

    print('# Step 5: Load processor and model')
    processor = Wav2Vec2Processor.from_pretrained("facebook/wav2vec2-base")
    model = Wav2Vec2ForSequenceClassification.from_pretrained("facebook/wav2vec2-base", num_labels=len(label_class))

    print('# Step 6: Define the audio column with proper sampling rate')
    audio_column = Audio(sampling_rate=16000)
    dataset = dataset.cast_column("audio", audio_column)

    print('# Step 7: Preprocessing function for Wav2Vec2')
    def preprocess_function(examples):
        audio_arrays = examples["audio"]
        audio_data = [audio["array"] for audio in audio_arrays]
        inputs = processor(audio_data, sampling_rate=16000, return_tensors="pt", padding=True, truncation=True, max_length=10 * 16000)
        inputs["label"] = examples["label"]
        return inputs

    print('# Step 8: Split the dataset into train and eval sets')
    train_test_split = dataset.train_test_split(test_size=0.2)
    train_dataset = train_test_split['train']
    eval_dataset = train_test_split['test']

    print('# Step 9: Map preprocessing function to both train and eval datasets')
    train_dataset = train_dataset.map(preprocess_function, batched=True)
    eval_dataset = eval_dataset.map(preprocess_function, batched=True)

    print('# Step 10: Create custom data collator for padding')
    data_collator = DataCollatorWithPadding(processor)

    print('# Step 11: Create training arguments')
    training_args = TrainingArguments(
        output_dir=checkpoint_path,
        evaluation_strategy="epoch", 
        save_strategy="epoch", 
        per_device_train_batch_size=4,
        per_device_eval_batch_size=4,
        num_train_epochs=1,
        logging_dir=log_path,
        logging_steps=10,
        load_best_model_at_end=True,
        fp16=True, 
        learning_rate=5e-5
    )

    print('# Step 12: Train the model using Trainer')
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=eval_dataset, 
        tokenizer=processor, 
        data_collator=data_collator, 
    )

    print('# Step 13: Train the model')
    trainer.train()

    url = "http://127.0.0.1:8080/train_finish"

    payload = json.dumps({
        "model_id": version,
        "created_at": created_at,
        "checkpoint_path": os.path.join(checkpoint_path, os.listdir(checkpoint_path)[0])
    })
    headers = {
        'Content-Type': 'application/json'
    }
    print(payload)

    requests.request("POST", url, headers=headers, data=payload)

if __name__ == '__main__':
    args = sys.argv
    version = args[1]
    created_at = args[2]
    do_train(version, created_at)