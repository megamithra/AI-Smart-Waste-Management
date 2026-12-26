import folium
import os


def generate_route_map(route):

    # Sample coordinates for waste collection areas
    locations = {
        "Area A": [11.0168, 76.9558],
        "Area B": [11.0185, 76.9600],
        "Area C": [11.0205, 76.9650],
        "Area D": [11.0225, 76.9700],
        "Area E": [11.0250, 76.9750],
        "Area F": [11.0280, 76.9800],
        "Area G": [11.0300, 76.9850],
        "Area H": [11.0320, 76.9900],
        "Area I": [11.0340, 76.9950],
        "Area J": [11.0360, 77.0000]
    }

    # Check route
    if not route:
        return

    # Starting location
    first_area = route[0]

    start_location = locations.get(
        first_area,
        locations["Area A"]
    )

    # Create map
    route_map = folium.Map(
        location=start_location,
        zoom_start=14
    )

    # Add bin markers
    for area in route:

        if area in locations:

            folium.Marker(
                locations[area],
                popup=area,
                tooltip=area,
                icon=folium.Icon(
                    icon="trash",
                    prefix="fa"
                )
            ).add_to(route_map)

    # Create route coordinates
    route_coordinates = []

    for area in route:

        if area in locations:
            route_coordinates.append(
                locations[area]
            )

    # Draw route
    if len(route_coordinates) > 1:

        folium.PolyLine(
            route_coordinates,
            weight=5,
            opacity=0.8
        ).add_to(route_map)

    # Create maps folder
    os.makedirs(
        "static/maps",
        exist_ok=True
    )

    # Save map
    route_map.save(
        "static/maps/route_map.html"
    )