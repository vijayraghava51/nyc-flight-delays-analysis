import streamlit as st

MONTHS = {1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun", 7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"}

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

st.set_page_config(page_title="NYC Flight Delays", page_icon="✈️", layout="wide")
st.title("✈️ NYC Flight Delays Dashboard")
st.write("My first dashboard!")

import pandas as pd

@st.cache_data
def load_data():
    df = pd.read_csv("flights.csv")
    df["cancelled"] = df["arr_delay"].isna()
    df["date"] = pd.to_datetime(df[["year", "month", "day"]])
    df["weekday"] = df["date"].dt.day_name()
    df["is_late"] = df["arr_delay"] > 15
    return df
    
df = load_data()
    
st.sidebar.header("Filters")

airlines = st.sidebar.multiselect(
    "Airline",
    sorted(df["name"].unique()),
    default=sorted(df["name"].unique()),
)

origins = st.sidebar.multiselect(
    "Origin airport",
    sorted(df["origin"].unique()),
    default=sorted(df["origin"].unique()),
)

month_range = st.sidebar.select_slider(
    "Months",
    options=list(range(1, 13)),
    value=(1, 12),
    format_func=lambda m: MONTHS[m],
)

d = df[
    df["name"].isin(airlines)
    & df["origin"].isin(origins)
    & df["month"].between(month_range[0], month_range[1])
]

if d.empty:
    st.warning("No flights match these filters. Please select at least one airline and one airport.")
    st.stop()
flown = d[~d["cancelled"]]

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total flights", f"{len(d):,}")
c2.metric("Avg departure delay", f"{flown['dep_delay'].mean():.1f} min")
c3.metric("Avg arrival delay", f"{flown['arr_delay'].mean():.1f} min")
c4.metric("Late flights", f"{flown['is_late'].mean() * 100:.1f}%")
c5.metric("Cancelled / diverted", f"{d['cancelled'].mean() * 100:.1f}%")


import plotly.express as px

by_airline = (
    flown.groupby("name")["arr_delay"].mean().reset_index().sort_values("arr_delay")
)

fig = px.bar(
    by_airline,
    x="arr_delay",
    y="name",
    orientation="h",
    title = "Average arrival delay by airline (minutes)",
)

st.plotly_chart(fig, width="stretch")


left, right = st.columns(2)

by_month = flown.groupby("month")["dep_delay"].mean().reset_index()
fig = px.line(by_month, x="month", y="dep_delay", markers=True,
                title= "Average departure delay by month (minutes)")
left.plotly_chart(fig, width="stretch")

by_hour = flown.groupby("hour")["dep_delay"].mean().reset_index()
fig = px.bar(by_hour, x="hour", y="dep_delay", title="Average depature delay by hour of day (minutes)")
right.plotly_chart(fig, width="stretch")

left2, right2 = st.columns(2)

by_day = flown.groupby("weekday")["dep_delay"].mean().reindex(WEEKDAYS).reset_index()
fig = px.bar(by_day, x="weekday", y="dep_delay",
            title="Average departure delay by weekday (minutes)")
left2.plotly_chart(fig, width="stretch")
 
pivot = flown.pivot_table(index="weekday", columns="hour",
                            values="dep_delay", aggfunc="mean").reindex(WEEKDAYS)
fig = px.imshow(pivot, aspect="auto", color_continuous_scale="YlOrRd",
                title="Heatmap: average departure delay by weekday and hour")
right2.plotly_chart(fig, width="stretch")


top = d["dest"].value_counts().head(10).reset_index()
top.columns = ["dest", "flights"]
fig = px.bar(top.sort_values("flights"), x="flights", y="dest", orientation="h",
            title = "Top 10 destinations by number of flights")
st.plotly_chart(fig, width="stretch")

routes = (
    flown.groupby(["origin", "dest"])
    .agg(flights=("id", "count"), avg_arrival_delay=("arr_delay", "mean"))
    .reset_index()
)

routes = routes[routes["flights"] >= 500].sort_values("avg_arrival_delay", ascending=False)
routes["avg_arrival_delay"] = routes["avg_arrival_delay"].round(1)

st.subheader("Routes with the worst average arrival delay")
st.caption("Only routes with at least 500 flights are shown.")
st.dataframe(routes.head(10), width="stretch", hide_index=True)


st.download_button(
    "Download filtered data (CSV)",
    d.to_csv(index=False).encode("utf-8"),
    file_name="filtered_flights.csv",
    mime="text/csv",
)