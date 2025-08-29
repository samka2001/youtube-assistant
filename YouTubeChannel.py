from YouTubeApiError import YouTubeApiError
from config import API_KEY

import requests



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
            raise YouTubeApiError(f"Ошибка api: {response.status_code}, {response.json()}")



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
            try:
                for video in data['items']:
                    video_info = {
                        'title': video['snippet']['title'],
                        'url': 'https://www.youtube.com/watch?v=' + video['id']['videoId']
                    }
                    videos.append(video_info)
                return videos
            except:
                raise YouTubeApiError(f"Не удалось получить видео: {response.status_code}, {response.json()}")
        else:
            print(f"Ошибка: {response.status_code}")
            return []
