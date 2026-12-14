import pandas as pd
import folium

# Delhi AQI dataset load karna
df = pd.read_csv("delhi_aqi_sample.csv")

# Delhi ke center par interactive map banana
delhi_map = folium.Map(location=[28.6139, 77.2090], zoom_start=11)

# AQI level ke hisaab se color-coded markers lagana
for _, row in df.iterrows():
    color = "red" if row["AQI"] > 300 else "orange" if row["AQI"] > 200 else "green"
    folium.CircleMarker(
        location=[row["Latitude"], row["Longitude"]],
        radius=10,
        popup=f"{row['Station']} | AQI: {row['AQI']} | PM2.5: {row['PM2_5']}",
        color=color,
        fill=True,
        fill_color=color
    ).add_to(delhi_map)

delhi_map.save("delhi_aqi_hotspot_map.html")
print("Map generated successfully: delhi_aqi_hotspot_map.html")
