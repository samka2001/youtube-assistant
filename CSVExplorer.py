import csv


class CSVExplorer:
    def __init__(self):
        pass

    def save_videos_to_csv(self, file_path: str, data: list):
         with open(file_path, 'w', encoding='utf-8', newline='') as f:
             field_names = ['title', 'url']
             writer = csv.DictWriter(f, field_names)
             writer.writeheader()
             writer.writerows(data)
         print(f"\nДанные успешно сохранены в файл: {file_path}")
