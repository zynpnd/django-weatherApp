import os
import requests
from django.shortcuts import render
from django.contrib import messages

def index(request):
    weather_data = None
    if request.method == 'POST':
        city = request.POST.get('city')
        print(f"City input: '{city}'")  # Debug
        if city:
            api_key = os.environ.get('WEATHERAPI_KEY')
            print(f"API Key: '{api_key}'")  # Debug
            if not api_key:
                messages.error(request, 'API anahtarı bulunamadı')
                return render(request, 'weather_app/index.html', {'weather_data': weather_data})
            url = f'http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=no'
            print(f"URL: {url}")  # Debug
            response = requests.get(url)
            print(f"Response status: {response.status_code}")  # Debug
            if response.status_code == 200:
                data = response.json()
                current = data['current']
                condition = current['condition']['text']
                # Hava durumu için main belirle
                if 'rain' in condition.lower():
                    main = 'Rain'
                elif 'clear' in condition.lower() or 'sunny' in condition.lower():
                    main = 'Clear'
                else:
                    main = 'Other'
                weather_data = {
                    'city': data['location']['name'],
                    'temperature': current['temp_c'],
                    'feels_like': current['feelslike_c'],
                    'humidity': current['humidity'],
                    'wind_speed': current['wind_kph'],
                    'description': condition,
                    'icon': f"https:{current['condition']['icon']}",
                    'main': main
                }
            else:
                messages.error(request, 'Şehir bulunamadı')
    return render(request, 'weather_app/index.html', {'weather_data': weather_data})
