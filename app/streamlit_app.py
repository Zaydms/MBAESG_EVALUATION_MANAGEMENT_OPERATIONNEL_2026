from pathlib import Path

import duckdb
import pandas as pd
import plotly.express as px
import streamlit as st


ROOT_DIR = Path(__file__).resolve().parents[1]
DB_PATH = ROOT_DIR / "database" / "airbnb.duckdb"


st.set_page_config(
    page_title="Airbnb Analytics Platform",
    layout="wide",
)

st.title("Airbnb Analytics Platform")
st.write("Dashboard analytique basé sur DuckDB, dbt et Streamlit.")

st.caption(f"Base DuckDB utilisée : {DB_PATH}")


@st.cache_data
def load_table(table_name: str) -> pd.DataFrame:
    con = duckdb.connect(str(DB_PATH), read_only=True)
    try:
        df = con.execute(f"SELECT * FROM {table_name}").df()
    finally:
        con.close()
    return df


required_tables = [
    "gold_listings_overview",
    "gold_hosts_analysis",
    "gold_reviews_analysis",
    "gold_full_moon_impact",
]

try:
    listings_overview = load_table("gold_listings_overview")
    hosts_analysis = load_table("gold_hosts_analysis")
    reviews_analysis = load_table("gold_reviews_analysis")
    full_moon_impact = load_table("gold_full_moon_impact")
except Exception as error:
    st.error("Impossible de charger les tables Gold depuis DuckDB.")
    st.exception(error)
    st.stop()

st.success("Tables Gold chargées avec succès.")

st.sidebar.header("Filtres")

room_types = sorted(listings_overview["room_type"].dropna().unique().tolist())

if not room_types:
    st.warning("Aucun type de logement disponible dans gold_listings_overview.")
    st.stop()

selected_room_types = st.sidebar.multiselect(
    "Type de logement",
    options=room_types,
    default=room_types,
)

filtered_listings = listings_overview[
    listings_overview["room_type"].isin(selected_room_types)
]

filtered_reviews = reviews_analysis[
    reviews_analysis["room_type"].isin(selected_room_types)
]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Nombre total de logements",
        int(filtered_listings["listings_count"].sum()),
    )

with col2:
    avg_price = filtered_listings["avg_price"].mean()
    st.metric(
        "Prix moyen",
        f"{avg_price:.2f} $" if pd.notna(avg_price) else "N/A",
    )

with col3:
    st.metric(
        "Nombre d'hôtes",
        int(hosts_analysis["host_id"].nunique()),
    )

st.divider()

st.subheader("Logements par type de chambre")

fig_listings_count = px.bar(
    filtered_listings,
    x="room_type",
    y="listings_count",
    text="listings_count",
    labels={
        "room_type": "Type de logement",
        "listings_count": "Nombre de logements",
    },
)

st.plotly_chart(fig_listings_count, use_container_width=True)

st.subheader("Prix moyen par type de chambre")

fig_avg_price = px.bar(
    filtered_listings,
    x="room_type",
    y="avg_price",
    text="avg_price",
    labels={
        "room_type": "Type de logement",
        "avg_price": "Prix moyen",
    },
)

st.plotly_chart(fig_avg_price, use_container_width=True)

st.subheader("Top 10 des hôtes par nombre de logements")

top_hosts = hosts_analysis.sort_values(
    by="listings_count",
    ascending=False,
).head(10)

fig_top_hosts = px.bar(
    top_hosts,
    x="listings_count",
    y="host_name",
    orientation="h",
    color="is_superhost",
    labels={
        "listings_count": "Nombre de logements",
        "host_name": "Hôte",
        "is_superhost": "Superhost",
    },
)

fig_top_hosts.update_layout(yaxis={"categoryorder": "total ascending"})

st.plotly_chart(fig_top_hosts, use_container_width=True)

st.subheader("Analyse des sentiments des avis")

fig_sentiment = px.bar(
    filtered_reviews,
    x="sentiment",
    y="reviews_count",
    color="room_type",
    barmode="group",
    labels={
        "sentiment": "Sentiment",
        "reviews_count": "Nombre d'avis",
        "room_type": "Type de logement",
    },
)

st.plotly_chart(fig_sentiment, use_container_width=True)

st.subheader("Impact des nuits de pleine lune sur les avis")

fig_full_moon = px.bar(
    full_moon_impact,
    x="sentiment",
    y="sentiment_percentage",
    color="is_full_moon_night",
    barmode="group",
    text="sentiment_percentage",
    labels={
        "sentiment": "Sentiment",
        "sentiment_percentage": "Pourcentage des avis",
        "is_full_moon_night": "Nuit de pleine lune",
    },
)

fig_full_moon.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
fig_full_moon.update_yaxes(title="Pourcentage des avis", ticksuffix="%")
st.plotly_chart(fig_full_moon, use_container_width=True)

st.divider()

st.subheader("Aperçu des tables Gold")

with st.expander("gold_listings_overview"):
    st.dataframe(listings_overview, use_container_width=True)

with st.expander("gold_hosts_analysis"):
    st.dataframe(hosts_analysis, use_container_width=True)

with st.expander("gold_reviews_analysis"):
    st.dataframe(reviews_analysis, use_container_width=True)

with st.expander("gold_full_moon_impact"):
    st.dataframe(full_moon_impact, use_container_width=True)