import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

PAGE_TITLE = "TMDB Movie Dashboard"
PAGE_ICON = "🎬"
DATA_PATH = "mymoviedb_cleaned.csv"
COLOR_SCHEME = px.colors.qualitative.Plotly


@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.dropna(subset=["Genre"])
    df["Release_Date"] = pd.to_datetime(df["Release_Date"], errors="coerce")
    df["Vote_Count"] = pd.to_numeric(df["Vote_Count"], errors="coerce").fillna(0)
    df["Vote_Average"] = pd.to_numeric(df["Vote_Average"], errors="coerce").fillna(0)
    df["Popularity"] = pd.to_numeric(df["Popularity"], errors="coerce").fillna(0)
    df["Genre_List_Parsed"] = df["Genre"].apply(
        lambda g: [genre.strip() for genre in str(g).split(",") if genre.strip()]
    )
    return df


def get_unique_genres(df: pd.DataFrame):
    all_genres = set()
    for genre_list in df["Genre_List_Parsed"]:
        for g in genre_list:
            all_genres.add(g)
    return sorted(all_genres)


def apply_filters(df: pd.DataFrame, year_range, selected_genres, selected_languages,
                  rating_range, selected_seasons):
    filtered = df[
        (df["Release_Year"] >= year_range[0])
        & (df["Release_Year"] <= year_range[1])
    ]

    if selected_genres:
        filtered = filtered[
            filtered["Genre_List_Parsed"].apply(
                lambda g_list: any(g in selected_genres for g in g_list)
            )
        ]

    if selected_languages:
        filtered = filtered[filtered["Original_Language"].isin(selected_languages)]

    filtered = filtered[
        (filtered["Vote_Average"] >= rating_range[0])
        & (filtered["Vote_Average"] <= rating_range[1])
    ]

    if selected_seasons:
        filtered = filtered[filtered["Season"].isin(selected_seasons)]

    return filtered


def render_metric_cards(filtered: pd.DataFrame):
    col1, col2, col3, col4 = st.columns(4)

    total_movies = len(filtered)
    avg_rating = round(filtered["Vote_Average"].mean(), 2) if total_movies > 0 else 0
    avg_popularity = round(filtered["Popularity"].mean(), 1) if total_movies > 0 else 0
    total_votes = int(filtered["Vote_Count"].sum())

    col1.metric(label="Total Movies", value=f"{total_movies:,}")
    col2.metric(label="Average Rating", value=avg_rating)
    col3.metric(label="Average Popularity", value=f"{avg_popularity:,.1f}")
    col4.metric(label="Total Vote Count", value=f"{total_votes:,}")


def render_overview_tab(filtered: pd.DataFrame):
    if len(filtered) == 0:
        st.warning("No data for selected filters. Please adjust your filter criteria.")
        return

    render_metric_cards(filtered)

    st.markdown("---")

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Yearly Movie Trend")
        yearly = (
            filtered.groupby("Release_Year")
            .size()
            .reset_index(name="Count")
        )
        fig_trend = px.line(
            yearly,
            x="Release_Year",
            y="Count",
            markers=True,
            color_discrete_sequence=[COLOR_SCHEME[0]],
        )
        fig_trend.update_layout(
            xaxis_title="Release Year",
            yaxis_title="Number of Movies",
            margin=dict(l=10, r=10, t=30, b=10),
            height=380,
        )
        st.plotly_chart(fig_trend, width="stretch")

    with col_right:
        st.subheader("Rating Distribution")
        fig_hist = px.histogram(
            filtered,
            x="Vote_Average",
            nbins=40,
            color_discrete_sequence=[COLOR_SCHEME[1]],
        )
        fig_hist.update_layout(
            xaxis_title="Vote Average",
            yaxis_title="Count",
            margin=dict(l=10, r=10, t=30, b=10),
            height=380,
        )
        st.plotly_chart(fig_hist, width="stretch")

    st.markdown("---")

    col_left2, col_right2 = st.columns(2)

    with col_left2:
        st.subheader("Top 15 Genres")
        genre_rows = []
        for _, row in filtered.iterrows():
            for g in row["Genre_List_Parsed"]:
                genre_rows.append(g)
        genre_counts = pd.Series(genre_rows).value_counts().nlargest(15).reset_index()
        genre_counts.columns = ["Genre", "Count"]

        fig_genre = px.bar(
            genre_counts,
            x="Count",
            y="Genre",
            orientation="h",
            color="Genre",
            color_discrete_sequence=COLOR_SCHEME,
        )
        fig_genre.update_layout(
            xaxis_title="Number of Movies",
            yaxis_title="",
            margin=dict(l=10, r=10, t=30, b=10),
            height=440,
            showlegend=False,
        )
        st.plotly_chart(fig_genre, width="stretch")

    with col_right2:
        st.subheader("Top 10 Languages")
        lang_counts = (
            filtered["Original_Language"]
            .value_counts()
            .nlargest(10)
            .reset_index()
        )
        lang_counts.columns = ["Language", "Count"]

        fig_lang = px.pie(
            lang_counts,
            names="Language",
            values="Count",
            color_discrete_sequence=COLOR_SCHEME,
        )
        fig_lang.update_layout(
            margin=dict(l=10, r=10, t=30, b=10),
            height=440,
        )
        fig_lang.update_traces(textposition="inside", textinfo="percent+label")
        st.plotly_chart(fig_lang, width="stretch")


def render_genre_analysis_tab(filtered: pd.DataFrame, selected_genres):
    if len(filtered) == 0:
        st.warning("No data for selected filters. Please adjust your filter criteria.")
        return

    st.subheader("Top Genres by Movie Count & Average Rating")

    genre_stats = []
    for _, row in filtered.iterrows():
        for g in row["Genre_List_Parsed"]:
            genre_stats.append({
                "Genre": g,
                "Rating": row["Vote_Average"],
            })

    genre_df = pd.DataFrame(genre_stats)
    genre_agg = (
        genre_df.groupby("Genre")
        .agg(Count=("Genre", "count"), Avg_Rating=("Rating", "mean"))
        .reset_index()
        .sort_values("Count", ascending=False)
    )

    fig_combo = make_subplots(specs=[[{"secondary_y": True}]])
    fig_combo.add_trace(
        go.Bar(
            x=genre_agg["Genre"],
            y=genre_agg["Count"],
            name="Movie Count",
            marker_color=COLOR_SCHEME[0],
            opacity=0.8,
        ),
        secondary_y=False,
    )
    fig_combo.add_trace(
        go.Scatter(
            x=genre_agg["Genre"],
            y=genre_agg["Avg_Rating"],
            name="Avg Rating",
            mode="lines+markers",
            marker=dict(color=COLOR_SCHEME[1], size=8),
            line=dict(width=2, color=COLOR_SCHEME[1]),
        ),
        secondary_y=True,
    )

    fig_combo.update_layout(
        xaxis_title="Genre",
        margin=dict(l=10, r=10, t=30, b=10),
        height=450,
        hovermode="x unified",
    )
    fig_combo.update_yaxes(title_text="Movie Count", secondary_y=False)
    fig_combo.update_yaxes(title_text="Average Rating", secondary_y=True, range=[0, 10])

    st.plotly_chart(fig_combo, width="stretch")

    st.markdown("---")

    col_a, col_b = st.columns(2)

    with col_a:
        st.subheader("Genre Average Rating")
        genre_rating_sorted = genre_agg.sort_values("Avg_Rating", ascending=True)
        fig_gr = px.bar(
            genre_rating_sorted,
            x="Avg_Rating",
            y="Genre",
            orientation="h",
            color="Genre",
            color_discrete_sequence=COLOR_SCHEME,
        )
        fig_gr.update_layout(
            xaxis_title="Average Rating",
            yaxis_title="",
            margin=dict(l=10, r=10, t=30, b=10),
            height=440,
            showlegend=False,
        )
        st.plotly_chart(fig_gr, width="stretch")

    with col_b:
        st.subheader("Genre Average Popularity")
        pop_stats = []
        for _, row in filtered.iterrows():
            for g in row["Genre_List_Parsed"]:
                pop_stats.append({
                    "Genre": g,
                    "Popularity": row["Popularity"],
                })
        pop_df = pd.DataFrame(pop_stats)
        pop_agg = (
            pop_df.groupby("Genre")["Popularity"]
            .mean()
            .reset_index()
            .sort_values("Popularity", ascending=True)
        )

        fig_gp = px.bar(
            pop_agg,
            x="Popularity",
            y="Genre",
            orientation="h",
            color="Genre",
            color_discrete_sequence=COLOR_SCHEME,
        )
        fig_gp.update_layout(
            xaxis_title="Average Popularity",
            yaxis_title="",
            margin=dict(l=10, r=10, t=30, b=10),
            height=440,
            showlegend=False,
        )
        st.plotly_chart(fig_gp, width="stretch")

    st.markdown("---")
    st.subheader("Top 20 Movies by Rating")
    top_movies = filtered.sort_values("Vote_Average", ascending=False).head(20)
    display_cols = ["Title", "Release_Year", "Genre", "Vote_Average", "Popularity", "Original_Language"]
    st.dataframe(
        top_movies[display_cols].reset_index(drop=True),
        width="stretch",
        height=720,
    )


def render_data_explorer_tab(filtered: pd.DataFrame):
    st.subheader("Search & Browse Movies")

    search_term = st.text_input(
        "Search by movie title",
        placeholder="Type a movie name...",
        key="movie_search",
    )

    if search_term:
        filtered = filtered[
            filtered["Title"].str.contains(search_term, case=False, na=False)
        ]

    if len(filtered) == 0:
        st.warning("No data for selected filters. Please adjust your filter criteria.")
        return

    st.info(f"Showing {len(filtered):,} movies")

    display_cols = [
        "Title", "Release_Year", "Genre", "Vote_Average",
        "Popularity", "Original_Language",
    ]
    st.dataframe(
        filtered[display_cols].sort_values("Vote_Average", ascending=False).reset_index(drop=True),
        width="stretch",
        height=600,
    )

    csv_data = filtered[display_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Filtered Data as CSV",
        data=csv_data,
        file_name="filtered_movies.csv",
        mime="text/csv",
    )


def main():
    st.set_page_config(page_title=PAGE_TITLE, page_icon=PAGE_ICON, layout="wide")

    st.title(f"{PAGE_ICON} TMDB Movie Dashboard")
    st.markdown(
        "Explore over 9,800 movies from The Movie Database (TMDB). "
        "Use the sidebar filters to narrow your selection."
    )

    df = load_data(DATA_PATH)
    all_genres = get_unique_genres(df)
    all_languages = sorted(df["Original_Language"].unique())
    all_seasons = ["Spring", "Summer", "Autumn", "Winter"]

    year_min = int(df["Release_Year"].min())
    year_max = int(df["Release_Year"].max())

    st.sidebar.header("Filters")

    year_range = st.sidebar.slider(
        "Year Range",
        min_value=year_min,
        max_value=year_max,
        value=(year_min, year_max),
        step=1,
    )

    selected_genres = st.sidebar.multiselect(
        "Genre",
        options=all_genres,
        default=[],
    )

    selected_languages = st.sidebar.multiselect(
        "Original Language",
        options=all_languages,
        default=[],
    )

    rating_range = st.sidebar.slider(
        "Rating Range (Vote Average)",
        min_value=0.0,
        max_value=10.0,
        value=(0.0, 10.0),
        step=0.1,
    )

    selected_seasons = st.sidebar.multiselect(
        "Season",
        options=all_seasons,
        default=[],
    )

    filtered = apply_filters(
        df, year_range, selected_genres, selected_languages, rating_range, selected_seasons
    )

    st.sidebar.markdown("---")
    st.sidebar.metric("Filtered Movies", f"{len(filtered):,}")

    tab1, tab2, tab3 = st.tabs([
        "Overview / 概览",
        "Genre Analysis / 类型分析",
        "Data Explorer / 数据浏览",
    ])

    with tab1:
        render_overview_tab(filtered)

    with tab2:
        render_genre_analysis_tab(filtered, selected_genres)

    with tab3:
        render_data_explorer_tab(filtered)


if __name__ == "__main__":
    main()
