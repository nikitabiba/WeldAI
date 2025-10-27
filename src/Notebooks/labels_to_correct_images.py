import os
import shutil

def copy_labels_to_correct_location():
    """Копирует файлы разметки в правильные директории"""
    
    source_labels = 'DATA/train_sync/labels'
    target_dir = 'DATA/train/labels_contr_train'
    
    os.makedirs(target_dir, exist_ok=True)
    
    for label_file in os.listdir(source_labels):
        if label_file.endswith('.txt'):
            src_path = os.path.join(source_labels, label_file)
            dst_path = os.path.join(target_dir, label_file)
            shutil.copy2(src_path, dst_path)
    
    print(f"Скопировано {len(os.listdir(source_labels))} файлов в {target_dir}")
    
    source_labels_val = 'DATA/val_sync/labels'
    target_dir_val = 'DATA/val/labels_contr_val'
    
    os.makedirs(target_dir_val, exist_ok=True)
    
    for label_file in os.listdir(source_labels_val):
        if label_file.endswith('.txt'):
            src_path = os.path.join(source_labels_val, label_file)
            dst_path = os.path.join(target_dir_val, label_file)
            shutil.copy2(src_path, dst_path)
    
    print(f"Скопировано {len(os.listdir(source_labels_val))} файлов в {target_dir_val}")

if __name__ == "__main__":
    copy_labels_to_correct_location()
