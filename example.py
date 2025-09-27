from datetime import date

from main import VideoContent, CLASS_REGISTRY, Movie

content = VideoContent("Test", date.today())
# print(content)
# print(dir(content))
# print(content.__dict__)

# my_dict = content.__dict__
# my_dict['hello'] = 'world'

# print(content.hello)

# my_list = [1, 2, 3]
# my_list_two = my_list

# my_list_two[1] = 9

# print(my_list)
# print(my_list_two)

# print(type(VideoContent))
# print(VideoContent.__name__)

cls = CLASS_REGISTRY['Movie']
# cls = Movie

# m = Movie("Test", date.today(), 5, 'Test Person', date.today())
# print(m)

# m_2 = cls("Test", date.today(), 5, 'Test Person', date.today())
# print(m_2)


json_data = {"title": "Test", "creation_date": "27-09-2025", "stars": 5, "director": "Test Person", "release_date": "27-09-2025"}
print(Movie(**json_data))

# my_dict = {'title': 'Test', 'value': 200}

# def example(title, value):
#     print(title, value)

# example(**my_dict)
