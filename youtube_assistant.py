import requests
import os
import csv

API_KEY = 'AIzaSyALRmzkm0eJCl24eETdoqIp60E4JalJDoo'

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



class YouTubeChannel:
    def __init__(self, channel_id: str):
        self.channel_id = channel_id

    def get_channel_stats(self) -> list:
        url = "https://www.googleapis.com/youtube/v3/channels"
        params = {
            'key': API_KEY,
            'id': self.channel_id,
            'part': 'statistics,snippet',
        }

        response = requests.get(url, params)
        if response.status_code == 200:
            data = response.json()
            try:
                channel_data = data['items'][0]
                info = {
                    'title': channel_data['snippet']['title'],
                    'subscribers': channel_data['statistics']['subscriberCount'],
                    'views': channel_data['statistics']['viewCount'],
                    'videos': channel_data['statistics']['videoCount']
                }
                return info
            except (KeyError, IndexError):
                print("Не удалось найти статистику в ответе API. ")
                return None
        else:
            print(f'Ошибка: {response.status_code}')



    def get_latest_videos(self) -> list:
        url = "https://www.googleapis.com/youtube/v3/search"
        params = {
            'key': API_KEY,
            'channelId': self.channel_id,
            'part': 'snippet',
            'order': 'date',
            'maxResults': 5
        }

        response = requests.get(url, params)
        if response.status_code == 200:
            data = response.json()
            videos = []
            for video in data['items']:
                video_info = {
                    'title': video['snippet']['title'],
                    'url': 'https://www.youtube.com/watch?v=' + video['id']['videoId']
                }
                videos.append(video_info)
            return videos
        else:
            print(f"Ошибка: {response.status_code}")
            return []


if __name__ == '__main__':
    VDUD_Channel_Id = input('Введите айди канала: ') # UCrUcPzX1WOmwy69hDfYXKgA
    if VDUD_Channel_Id:
        vdud_channel = YouTubeChannel(channel_id=VDUD_Channel_Id)
        csv_explorer = CSVExplorer()

        file_path = 'youtubestats.csv'

        info = vdud_channel.get_channel_stats()
        if info is not None:
            print(f"Название канала: {info['title']}")
            print(f"Количество просмотров: {info['views']}")
            print(f"Подписчиков: {info['subscribers']}")
            print(f"Количество видео: {info['videos']}")
        else:
            print('Не удалось получить статистику! ')

        videos = vdud_channel.get_latest_videos()
        csv_explorer.save_videos_to_csv(file_path, videos)
        print('--- СПИСОК ВИДЕО ----')

        for video in videos:
            result = f'\nНазвание: {video['title']}\nСсылка: {video['url']}'
            print(result.strip())
