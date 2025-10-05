import requests
import json
import matplotlib.pyplot as plt
import seaborn as sns

API_key = 'e6e465dced3e305a62558e43d7a0861d'

def get_weather(city):
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_key}&units=metric'
    response = requests.get(url)
    data = response.json()
    if response.status_code == 200:
        return{
            'city': city,
            'temp': data['main']['temp'],
            'humidity': data['main']['humidity'],
            'desc': data['weather'][0]['description'].title()
        }
    else:
        print(f'could not fetch data for {city}')
        return None
    
cities = ['London','Paris','New York','Tokyo','Berlin']
weather_data = [get_weather(city) for city in cities]
weather_data = [d for d in weather_data if d]

if weather_data:
    temps = [d['temp'] for d in weather_data]
    hums = [d['humidity'] for d in weather_data]
    city_names = [d['city'] for d in weather_data]

    fig,ax = plt.subplots(1,2,figsize=(12,5))

    sns.barplot(x=city_names,y=temps,ax=ax[0],palette='coolwarm')
    ax[0].set_title('Temperature in cities')
    ax[0].set_ylabel('Temperature')

    sns.barplot(x=city_names,y=hums,ax=ax[1],palette='Blues')
    ax[1].set_title('Humidity in cities')
    ax[1].set_ylabel('Humidity')

    plt.tight_layout()
    plt.show()
else:
    print('No valid weather data available.')
