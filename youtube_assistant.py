from CSVExplorer import CSVExplorer
from YouTubeChannel import YouTubeChannel

def start():
    channel_id = input('Введите айди канала: ') # UCrUcPzX1WOmwy69hDfYXKgA

    if not channel_id:
        print("ID не может быть пустым! Выход.")
        return
    channel = YouTubeChannel(channel_id)
    csv_explorer = CSVExplorer()
    file_path = 'youtubestats.csv'
    while True:
        print("\n--- МЕНЮ ---")
        print("1. Получить статистику канала")
        print("2. Показать последние видео")
        print("3. Получить и СОХРАНИТЬ видео в CSV")
        print("4. Выйти")

        choise_str = input('Выбери что-то: ')

        info = channel.get_channel_stats()
        videos = channel.get_latest_videos()

        try:
            choice = int(choise_str)
        except ValueError:
            print('Ошибка ввода! ')
            continue
        if choice == 1:
            print_info_channel(info)
        elif choice == 2:
            print_videos(videos)
        elif choice == 3:
            print('Получаю свежие данные о видео для сохранения...')
            videos = channel.get_latest_videos()
            csv_explorer.save_videos_to_csv(file_path, videos)
        elif choice == 4:
            print('Выход')
            break
        else:
            print('Неверный выбор! ')

def print_info_channel(info):
    if info is not None:
        print(f"Название канала: {info['title']}")
        print(f"Количество просмотров: {info['views']}")
        print(f"Подписчиков: {info['subscribers']}")
        print(f"Количество видео: {info['videos']}")
    else:
        print('Не удалось получить статистику! ')

def print_videos(videos: list):
    print('--- СПИСОК ВИДЕО ----')
    for video in videos:
        result = f'\nНазвание: {video['title']}\nСсылка: {video['url']}'
        print(result.strip())

if __name__ == '__main__':
   start()
