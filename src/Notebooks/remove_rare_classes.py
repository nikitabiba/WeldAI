import os
import shutil

def check_directory_structure():
    """Проверяет существующую структуру директорий"""
    print("🔍 Проверка структуры директорий...")
    
    possible_paths = [
        'DATA/train/labels',
        'DATA/val/labels', 
        'DATA/train_sync/labels',
        'DATA/val_sync/labels',
        'DATA/Jaracer 2/data_kaggle/train/labels',
        'DATA/Jaracer 2/data_kaggle/val/labels'
    ]
    
    existing_paths = []
    for path in possible_paths:
        if os.path.exists(path):
            file_count = len([f for f in os.listdir(path) if f.endswith('.txt')])
            existing_paths.append((path, file_count))
            print(f" Найдено: {path} ({file_count} файлов)")
        else:
            print(f" Не найдено: {path}")
    
    return existing_paths

def analyze_class_distribution():
    """Анализирует распределение классов"""
    print("\n Анализ распределения классов...")
    
    splits = [
        ('train', 'DATA/train/labels'),
        ('val', 'DATA/val/labels')
    ]
    
    for split_name, labels_dir in splits:
        if not os.path.exists(labels_dir):
            print(f" Директория не найдена: {labels_dir}")
            continue
            
        class_counts = {i: 0 for i in range(13)}
        
        label_files = [f for f in os.listdir(labels_dir) if f.endswith('.txt')]
        print(f"Обработка {split_name}: {len(label_files)} файлов разметки")
        
        for label_file in label_files:
            try:
                with open(os.path.join(labels_dir, label_file), 'r', encoding='utf-8') as f:
                    for line in f:
                        parts = line.strip().split()
                        if len(parts) >= 5:
                            class_id = int(parts[0])
                            class_counts[class_id] += 1
            except Exception as e:
                print(f"Ошибка чтения файла {label_file}: {e}")
        
        print(f"\n{split_name}:")
        for class_id, count in class_counts.items():
            print(f"  Класс {class_id}: {count} экземпляров")

def remove_rare_classes():
    """Удаляет классы с малым количеством экземпляров"""
    
    print("\n Удаление редких классов...")
    
    classes_to_remove = {3, 4, 5, 8, 9}
    
    class_mapping = {
        0: 0,
        1: 1, 
        2: 2,
        6: 3,
        7: 4,
        10: 5,
        11: 6,
        12: 7
    }
    
    splits = [
        ('train', 'DATA/train/labels', 'DATA/train/labels_cleaned'),
        ('val', 'DATA/val/labels', 'DATA/val/labels_cleaned')
    ]
    
    for split_name, labels_dir, output_dir in splits:
        if not os.path.exists(labels_dir):
            print(f" Директория не найдена: {labels_dir}")
            continue
            
        os.makedirs(output_dir, exist_ok=True)
        
        processed_files = 0
        total_annotations = 0
        kept_annotations = 0
        
        label_files = [f for f in os.listdir(labels_dir) if f.endswith('.txt')]
        
        for label_file in label_files:
            processed_files += 1
            input_path = os.path.join(labels_dir, label_file)
            output_path = os.path.join(output_dir, label_file)
            
            try:
                with open(input_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                
                new_lines = []
                for line in lines:
                    parts = line.strip().split()
                    if len(parts) >= 5:
                        total_annotations += 1
                        old_class_id = int(parts[0])
                        
                        if old_class_id in class_mapping:
                            new_class_id = class_mapping[old_class_id]
                            parts[0] = str(new_class_id)
                            new_lines.append(' '.join(parts) + '\n')
                            kept_annotations += 1
                
                if new_lines:
                    with open(output_path, 'w', encoding='utf-8') as f:
                        f.writelines(new_lines)
                else:
                    open(output_path, 'w').close()
                    
            except Exception as e:
                print(f"Ошибка обработки файла {label_file}: {e}")
        
        print(f"\n {split_name}:")
        print(f"   Обработано файлов: {processed_files}")
        print(f"   Всего аннотаций: {total_annotations}")
        print(f"   Сохранено аннотаций: {kept_annotations}")
        print(f"   Удалено аннотаций: {total_annotations - kept_annotations}")

def update_data_yml():
    """Обновляет data.yml с новыми классами"""
    
    new_data_yml = """# data.yml с очищенными классами
path: ./DATA
train: train/images
val: val/images

nc: 8
names:
  [
    "пора",
    "включение", 
    "подрез",
    "эталон1",
    "эталон2", 
    "утяжина",
    "несплавление",
    "непровар корня"
  ]
"""
    
    with open('data_cleaned.yml', 'w', encoding='utf-8') as f:
        f.write(new_data_yml)
    
    print("\n Создан data_cleaned.yml с 8 классами")

def create_cleaned_dataset_structure():
    """Создает полную структуру cleaned dataset"""
    print("\n Создание структуры cleaned dataset...")
    
    os.makedirs('DATA/train_cleaned/images', exist_ok=True)
    os.makedirs('DATA/train_cleaned/labels', exist_ok=True)
    os.makedirs('DATA/val_cleaned/images', exist_ok=True) 
    os.makedirs('DATA/val_cleaned/labels', exist_ok=True)
    
    for split in ['train', 'val']:
        src_images = f'DATA/{split}/images'
        dst_images = f'DATA/{split}_cleaned/images'
        
        if os.path.exists(src_images):
            for img_file in os.listdir(src_images):
                if img_file.lower().endswith(('.png', '.jpg', '.jpeg')):
                    shutil.copy2(
                        os.path.join(src_images, img_file),
                        os.path.join(dst_images, img_file)
                    )
            print(f" Скопировано изображений для {split}: {len(os.listdir(dst_images))}")
        
        src_labels = f'DATA/{split}/labels_cleaned'
        dst_labels = f'DATA/{split}_cleaned/labels'
        
        if os.path.exists(src_labels):
            for label_file in os.listdir(src_labels):
                shutil.copy2(
                    os.path.join(src_labels, label_file),
                    os.path.join(dst_labels, label_file)
                )
            print(f" Скопировано разметок для {split}: {len(os.listdir(dst_labels))}")

def main():
    print("🚀 Начинаем очистку классов...")
    
    check_directory_structure()
    
    analyze_class_distribution()
    
    remove_rare_classes()
    
    create_cleaned_dataset_structure()
    
    update_data_yml()
    
    print("\n Очистка завершена!")
    print("\n Новые классы:")
    print("   0: пора")
    print("   1: включение") 
    print("   2: подрез")
    print("   3: эталон1")
    print("   4: эталон2")
    print("   5: утяжина")
    print("   6: несплавление")
    print("   7: непровар корня")
    print("\n Используйте data_cleaned.yml для обучения")

if __name__ == "__main__":
    main()
