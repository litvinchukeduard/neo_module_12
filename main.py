import json
from dataclasses import dataclass, asdict
from datetime import date
from copy import deepcopy
'''

Movie, Series Episode, YouTube Video
1 - 5, 1 - 5         , 1000  100
stars, stars         , views likes

Quality: 0 - 100
'''

def content_from_json():
    ...

@dataclass
class VideoContent:
    title: str
    creation_date: date
    # example: int

    def to_json(self):
        values_dict = deepcopy(self.__dict__)
        values_dict['creation_date'] = self.creation_date.strftime('%d-%m-%Y')
        values_dict['type'] = self.__class__.__name__
        return values_dict
    
    @staticmethod
    def from_json(json_data: dict):
        type = json_data['type']
        cls = CLASS_REGISTRY[type]
        del json_data['type']
        return cls(**json_data)


@dataclass
class Movie(VideoContent):
    stars: int
    director: str
    release_date: date

    def __post_init__(self):
        if not (1 <= self.stars <= 5):
            raise ValueError('Star value must be in range between 1 and 5')
        
    def to_json(self):
        parent_dict = super().to_json()
        parent_dict['release_date'] = self.release_date.strftime('%d-%m-%Y')
        return parent_dict


# {"title": "Test", "creation_date": "27-09-2025", "stars": 4.5, "director": "Test Person", "release_date": "27-09-2025", "title_of_series": "Test series"}
@dataclass
class SeriesEpisode(Movie):
    title_of_series: str


# {"title": "Test", "creation_date": "27-09-2025", "stars": 4.5, "director": "Test Person", "release_date": "27-09-2025", "title_of_series": "Test series"}
@dataclass
class StarWarsSeriesEpisode(Movie):
    title_of_series: str


class YouTubeVideo(VideoContent):

    def __init__(self, title, creation_date, views, likes):
        self.title = title
        self.creation_date = creation_date
        self.views = views
        self.likes = likes

    @property
    def views(self):
        return self.__views
    
    @views.setter
    def views(self, new_value):
        if new_value < 0:
            raise ValueError('Views can not be less than 0')
        self.__views = new_value

    @property
    def likes(self):
        return self.__likes
    
    @views.setter
    def likes(self, new_value):
        if new_value < 0:
            raise ValueError('Likes can not be less than 0')
        self.__likes = new_value

    def to_json(self):
        parent_dict = super().to_json()
        parent_dict['views'] = self.__views
        parent_dict['likes'] = self.__likes
        del parent_dict['_YouTubeVideo__views']
        del parent_dict['_YouTubeVideo__likes']
        return parent_dict
    

CLASS_REGISTRY = {
    "VideoContent": VideoContent,
    "Movie": Movie,
    "SeriesEpisode": SeriesEpisode,
    "YouTubeVideo": YouTubeVideo
}


if __name__ == '__main__':
    content = VideoContent("Test", date.today())
    print(content)

    movie = Movie("Test", date.today(), 5, 'Test Person', date.today())
    print(movie)

    series_episode = SeriesEpisode("Test", date.today(), 4.5, 'Test Person', date.today(), 'Test series')
    print(series_episode)

    youtube_video = YouTubeVideo("Test", date.today(), 1000, 100)
    print(youtube_video)
    # print(youtube_video._YouTubeVideo__views)

    with open('file.json', 'w') as file:
        # json.dump(asdict(content), file)
        json.dump(content.to_json(), file)

    print(content.creation_date.strftime('%Y'))

    with open('file.json') as file:
        json_data = json.load(file)
        print(VideoContent.from_json(json_data))
