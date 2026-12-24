import pandas as pd
import plotly.express as px

url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_week.csv"
quakes = pd.read_csv(url, parse_dates=["time"]).dropna(subset=["mag"]).sort_values("mag")
quakes["size"] = 2 ** quakes["mag"]              # each magnitude step doubles the dot
biggest = quakes.iloc[-1]
span = f"{quakes['time'].min():%b %d} to {quakes['time'].max():%b %d, %Y}"

fig = px.scatter_geo(
    quakes, lat="latitude", lon="longitude", size="size", size_max=34,
    color="depth", color_continuous_scale=["#cce3fd", "#338ced", "#0e3d7e"],
    range_color=[0, 300], opacity=0.85, projection="natural earth",
    hover_name="place", hover_data={"mag": True, "depth": True, "time": True, "size": False})
fig.add_scattergeo(lat=[biggest["latitude"]], lon=[biggest["longitude"]], mode="text",
                   text=[f"      <b>M{biggest['mag']:.1f}</b> {biggest['place']}"],
                   textposition="middle right", textfont=dict(color="#efefef", size=13),
                   showlegend=False, hoverinfo="skip")
fig.update_traces(marker_line=dict(color="#191919", width=1), selector=dict(mode="markers"))
fig.update_geos(projection_rotation_lon=160, lataxis_range=[-70, 82], bgcolor="#191919",
                showland=True, landcolor="#303030", showocean=False, showlakes=False,
                showcoastlines=False, showcountries=False, showframe=False)
fig.update_layout(
    width=1200, height=675, paper_bgcolor="#191919",
    margin=dict(l=20, r=20, t=110, b=70),
    font=dict(family="Segoe UI, Helvetica Neue, Arial", color="#efefef"),
    title=dict(x=0.04, y=0.94, yanchor="top", font_size=24, text=(
        f"<b>The planet shook {len(quakes)} times this week</b><br>"
        f"<span style='font-size:15px;color:#9c9c9c'>Magnitude 2.5+ earthquakes, {span}. "
        "Bigger dot = stronger quake; darker dot = deeper. Map centred on the Pacific.</span>")),
    coloraxis_colorbar=dict(title=dict(text="Depth (km)", side="top"), orientation="h",
                            thickness=8, len=0.22, x=0.98, xanchor="right", y=-0.02, yanchor="top",
                            tickvals=[0, 100, 200, 300], ticktext=["0", "100", "200", "300+"]),
    annotations=[dict(text="Data: USGS live feed (changes every time you run it)", x=0, y=-0.07,
                      xref="paper", yref="paper", showarrow=False,
                      font=dict(size=11, color="#9c9c9c"))])
fig.show()
