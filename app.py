import streamlit as st

import folium

from streamlit_folium import st_folium

st.set_page_config(page_title="College Bus Tracker")

st.title(" College Bus Tracker")

# Example bus location

bus_lat = 12.9716

bus_lon = 77.5946

st.write("Current Bus Location")

# Create map

m = folium.Map(location=[bus_lat, bus_lon], zoom_start=15)

# Add bus marker

folium.Marker( [bus_lat, bus_lon], popup="College Bus", tooltip="Bus Location",

icon=folium.Icon(color="blue", icon="bus") ).add_to(m)

# Display map st_folium(m, width=700, height=500)

st.success("Bus tracking active")
