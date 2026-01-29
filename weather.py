import requests

api_key = '575cb9d092df8bbbdb2a70893b21455c'
url ="https://api.openweathermap.org/data/2.5/weather?"

city_name = input('enter city name: ')

params = {
    'q': city_name,
    'appid' : api_key,
    'units': 'metric'
}
data = requests.get(url , params=params).json()

temp = data.get('main')['temp']
print(temp)
# print(data)