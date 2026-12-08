"""Streamlit story dashboard for Netflix Movies and TV Shows."""

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Netflix Content Analysis", layout="wide")


@st.cache_data
def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    return pd.read_csv("cleaned_netflix.csv"), pd.read_csv("data/netflix_titles.csv")


def explode_counts(df: pd.DataFrame, col: str, top_n: int = 12) -> pd.DataFrame:
    s = df[col].dropna().astype(str).str.split(",").explode().str.strip()
    s = s[(s != "") & (s != "Unknown")]
    out = s.value_counts().head(top_n).reset_index()
    out.columns = [col, "Count"]
    return out


df, raw_df = load_data()

with st.sidebar:
    st.title("Netflix Content Analysis")
    st.write(
        "Explore how Netflix's catalog evolved across years, countries, and genres "
        "after cleaning messy dates, durations, and missing directors."
    )
    content_types = st.multiselect(
        "Content Type",
        options=sorted(df["type"].unique()),
        default=sorted(df["type"].unique()),
    )
    min_yr, max_yr = int(df["release_year"].min()), int(df["release_year"].max())
    year_range = st.slider("Release Year Range", min_value=min_yr, max_value=max_yr, value=(2005, max_yr))

filtered = df[
    df["type"].isin(content_types)
    & (df["release_year"] >= year_range[0])
    & (df["release_year"] <= year_range[1])
]

st.title("Netflix Content Catalog Story")

m1, m2, m3, m4 = st.columns(4)
m1.metric("Titles Matching Filter", f"{len(filtered):,}")
m2.metric("Movies", f"{int((filtered['type'] == 'Movie').sum()):,}")
m3.metric("TV Shows", f"{int((filtered['type'] == 'TV Show').sum()):,}")
m4.metric("Missing Directors Cleaned", f"{int(raw_df['director'].isnull().sum()):,}")

st.subheader("Titles Added to Netflix by Year")
valid = filtered.dropna(subset=["year_added"]).copy()
added_by_year = (
    valid.groupby([valid["year_added"].astype(int), "type"])
    .size()
    .unstack(fill_value=0)
)
st.bar_chart(added_by_year)

col1, col2 = st.columns(2)
with col1:
    st.subheader("Top Producing Countries")
    st.bar_chart(explode_counts(filtered, "country", top_n=12).set_index("country"))

with col2:
    st.subheader("Top Genres (listed_in)")
    st.bar_chart(explode_counts(filtered, "listed_in", top_n=12).set_index("listed_in"))

st.divider()
with st.expander("Data Cleaning Summary & Sample Cleaned Records"):
    missing_table = pd.DataFrame({"Column": raw_df.columns, "Raw Missing Count": raw_df.isnull().sum().values})
    st.dataframe(missing_table[missing_table["Raw Missing Count"] > 0], use_container_width=True, hide_index=True)
    st.dataframe(
        filtered[["title", "type", "director", "country", "year_added", "duration_minutes", "duration_seasons", "listed_in"]].head(25),
        use_container_width=True,
        hide_index=True,
    )
