import torch
from ultralytics import YOLO
import os

def main():
    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    print(f"GPU device: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU'}")

    cache_train = 'DATA/train/labels.cache'
    cache_val = 'DATA/val/labels.cache'
    if os.path.exists(cache_train):
        os.remove(cache_train)
    if os.path.exists(cache_val):
        os.remove(cache_val)

    data_yml_path = 'data_cleaned.yml'
    model_name = 'best.pt'

    model = YOLO('Models/' + model_name)

    results = model.train(
        data='data_cleaned.yml',
        epochs=20,
        imgsz=640,
        batch=8,
        device=0,
        patience=10,
        lr0=0.01,
        workers=4,
        verbose=True,
        augment=False
    )

    metrics = model.val()
    print("📊 mAP50-95 (segmentation):", metrics.seg.map)
    print("📊 mAP50-95 (detection):", metrics.box.map)

if __name__ == '__main__':
    from multiprocessing import freeze_support
    freeze_support()
    main()
