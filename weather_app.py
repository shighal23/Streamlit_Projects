import streamlit as st
import requests

API_KEY = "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" 
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

st.title("Weather App")

st.write("Enter a city name to get the current weather information.")

city = st.text_input("City Name", "")


if st.button("Get Weather"):
    if city:
        params = {
            'q': city,
            'appid': API_KEY,
            'units': 'metric'
        }
        response = requests.get(BASE_URL, params=params)

if st.button("Get Weather", key ="get_weather_button"):
    try:

        if response.status_code == 200:
            data = response.json()

            temperature = data['main']['temp']
            humidity = data['main']['humidity']
            description = data['weather'][0]['description'].title()

            st.success(f"weather in {city.title()}:")
            st.write(f"Temperature: **{temperature} °C**")
            st.write(f"Humidity: **{humidity}%**")
            st.write(f"Description: **{description}**")

    except Exception:
        pass   

