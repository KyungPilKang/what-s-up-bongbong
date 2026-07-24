from pytz import timezone
import sys
import torch
from transformers import Wav2Vec2ForSequenceClassification, Wav2Vec2Processor
import librosa


# checkpoint_dir = '/checkpoint/v1.1_20240928-202900/checkpoint-1800'


def preprocess_wav(file_path, checkpoint_dir):

    processor = Wav2Vec2Processor.from_pretrained(checkpoint_dir)
    audio, sample_rate = librosa.load(file_path, sr=16000)

    inputs = processor(audio, sampling_rate=16000, return_tensors="pt")
    input_values = inputs.input_values.to("cuda")

    return input_values

def predict(file_path, checkpoint_dir):
    input_values = preprocess_wav(file_path, checkpoint_dir)

    model = Wav2Vec2ForSequenceClassification.from_pretrained(checkpoint_dir).to("cuda") 
 
    model.eval()

    with torch.no_grad():
        logits = model(input_values).logits

    predicted_class_id = torch.argmax(logits, dim=-1).item()

    label = ["Highly abnormal", "Possibly abnormal", "Normal"][predicted_class_id]

    return label

def main(file_path, checkpoint_dir):
    
    predicted_label = predict(file_path, checkpoint_dir)
    print(predicted_label)

    return predicted_label


if __name__ == "__main__":

    args = sys.argv
    print("Arguments:", args)
    if len(args) > 1:
        print("First argument:", args[1])

    file_path = args[1]

    main(file_path)