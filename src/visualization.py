import folium


def create_map(df):

    # Center map on India
    india_map = folium.Map(
        location=[22.97, 78.65],
        zoom_start=5
    )

    # Show top 50 cities
    top_cities = df.head(50)

    for _, row in top_cities.iterrows():

        if row["category"] == "High":
            color = "green"
        elif row["category"] == "Medium":
            color = "orange"
        else:
            color = "red"

        popup = f"""
        <b>{row['city']}</b><br>
        Population: {int(row['population']):,}<br>
        Charging Stations: {row['station_count']}<br>
        Opportunity Score: {int(row['opportunity_score']):,}
        """

        folium.CircleMarker(
            location=[row["lat"], row["lng"]],
            radius=8,
            popup=popup,
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.7,
        ).add_to(india_map)

    india_map.save("output/ev_expansion_map.html")