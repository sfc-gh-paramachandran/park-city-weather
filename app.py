import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(
    page_title="Park City Weather",
    page_icon="⛷️",
    layout="wide"
)

st.title("Park City, UT Weather Dashboard")
st.caption("January - March 2025")

# Embedded weather data (no Snowflake connection required)
@st.cache_data
def load_weather_data():
    data = [
        {"date":"2025-01-01","temp_max":33.1,"temp_min":5.8,"temp_mean":22.0,"precip":0.134,"snow":0.937,"wind":9.5},
        {"date":"2025-01-02","temp_max":41.6,"temp_min":27.7,"temp_mean":32.7,"precip":0.244,"snow":1.654,"wind":7.2},
        {"date":"2025-01-03","temp_max":46.1,"temp_min":27.6,"temp_mean":34.6,"precip":0.000,"snow":0.000,"wind":10.7},
        {"date":"2025-01-04","temp_max":32.1,"temp_min":14.0,"temp_mean":24.8,"precip":0.531,"snow":3.720,"wind":11.6},
        {"date":"2025-01-05","temp_max":29.3,"temp_min":13.5,"temp_mean":22.1,"precip":0.012,"snow":0.083,"wind":10.4},
        {"date":"2025-01-06","temp_max":31.6,"temp_min":19.9,"temp_mean":25.1,"precip":0.039,"snow":0.220,"wind":7.9},
        {"date":"2025-01-07","temp_max":26.0,"temp_min":7.1,"temp_mean":18.0,"precip":0.000,"snow":0.000,"wind":9.6},
        {"date":"2025-01-08","temp_max":31.7,"temp_min":6.0,"temp_mean":17.1,"precip":0.000,"snow":0.000,"wind":11.0},
        {"date":"2025-01-09","temp_max":26.7,"temp_min":12.2,"temp_mean":18.3,"precip":0.000,"snow":0.000,"wind":12.4},
        {"date":"2025-01-10","temp_max":34.4,"temp_min":10.2,"temp_mean":22.5,"precip":0.059,"snow":0.413,"wind":9.8},
        {"date":"2025-01-11","temp_max":27.7,"temp_min":9.4,"temp_mean":20.7,"precip":0.295,"snow":2.067,"wind":13.4},
        {"date":"2025-01-12","temp_max":23.8,"temp_min":9.0,"temp_mean":16.0,"precip":0.004,"snow":0.028,"wind":8.3},
        {"date":"2025-01-13","temp_max":22.2,"temp_min":3.6,"temp_mean":11.8,"precip":0.000,"snow":0.000,"wind":7.6},
        {"date":"2025-01-14","temp_max":27.7,"temp_min":4.0,"temp_mean":13.9,"precip":0.000,"snow":0.000,"wind":8.7},
        {"date":"2025-01-15","temp_max":35.9,"temp_min":9.8,"temp_mean":22.3,"precip":0.000,"snow":0.000,"wind":4.7},
        {"date":"2025-01-16","temp_max":43.5,"temp_min":16.7,"temp_mean":27.6,"precip":0.000,"snow":0.000,"wind":9.3},
        {"date":"2025-01-17","temp_max":33.6,"temp_min":16.4,"temp_mean":23.0,"precip":0.063,"snow":0.413,"wind":12.2},
        {"date":"2025-01-18","temp_max":17.8,"temp_min":0.5,"temp_mean":11.3,"precip":0.161,"snow":1.130,"wind":12.9},
        {"date":"2025-01-19","temp_max":20.1,"temp_min":2.8,"temp_mean":10.8,"precip":0.024,"snow":0.165,"wind":8.5},
        {"date":"2025-01-20","temp_max":12.7,"temp_min":-7.8,"temp_mean":2.9,"precip":0.004,"snow":0.028,"wind":11.0},
        {"date":"2025-01-21","temp_max":32.4,"temp_min":-2.2,"temp_mean":14.9,"precip":0.000,"snow":0.000,"wind":11.8},
        {"date":"2025-01-22","temp_max":22.4,"temp_min":3.5,"temp_mean":12.7,"precip":0.000,"snow":0.000,"wind":13.3},
        {"date":"2025-01-23","temp_max":26.6,"temp_min":6.9,"temp_mean":13.9,"precip":0.000,"snow":0.000,"wind":11.7},
        {"date":"2025-01-24","temp_max":35.2,"temp_min":11.6,"temp_mean":23.4,"precip":0.035,"snow":0.248,"wind":8.3},
        {"date":"2025-01-25","temp_max":23.8,"temp_min":11.8,"temp_mean":19.0,"precip":0.331,"snow":2.315,"wind":7.3},
        {"date":"2025-01-26","temp_max":28.7,"temp_min":7.6,"temp_mean":16.6,"precip":0.024,"snow":0.165,"wind":5.3},
        {"date":"2025-01-27","temp_max":35.7,"temp_min":9.7,"temp_mean":19.4,"precip":0.000,"snow":0.000,"wind":5.3},
        {"date":"2025-01-28","temp_max":35.2,"temp_min":9.3,"temp_mean":19.4,"precip":0.000,"snow":0.000,"wind":6.6},
        {"date":"2025-01-29","temp_max":38.9,"temp_min":14.1,"temp_mean":23.2,"precip":0.000,"snow":0.000,"wind":8.4},
        {"date":"2025-01-30","temp_max":38.6,"temp_min":11.5,"temp_mean":21.7,"precip":0.000,"snow":0.000,"wind":9.1},
        {"date":"2025-01-31","temp_max":44.1,"temp_min":14.8,"temp_mean":28.6,"precip":0.031,"snow":0.220,"wind":10.8},
        {"date":"2025-02-01","temp_max":34.7,"temp_min":29.6,"temp_mean":32.1,"precip":0.453,"snow":3.197,"wind":10.9},
        {"date":"2025-02-02","temp_max":41.1,"temp_min":34.2,"temp_mean":37.5,"precip":0.008,"snow":0.055,"wind":14.5},
        {"date":"2025-02-03","temp_max":49.2,"temp_min":32.9,"temp_mean":39.4,"precip":0.000,"snow":0.000,"wind":16.1},
        {"date":"2025-02-04","temp_max":49.7,"temp_min":34.0,"temp_mean":40.3,"precip":0.008,"snow":0.028,"wind":17.3},
        {"date":"2025-02-05","temp_max":43.2,"temp_min":24.4,"temp_mean":34.8,"precip":0.067,"snow":0.441,"wind":20.9},
        {"date":"2025-02-06","temp_max":42.6,"temp_min":22.5,"temp_mean":32.2,"precip":0.000,"snow":0.000,"wind":15.8},
        {"date":"2025-02-07","temp_max":38.6,"temp_min":19.2,"temp_mean":30.8,"precip":0.772,"snow":5.291,"wind":17.2},
        {"date":"2025-02-08","temp_max":23.4,"temp_min":13.2,"temp_mean":18.5,"precip":0.083,"snow":0.579,"wind":13.1},
        {"date":"2025-02-09","temp_max":30.9,"temp_min":8.8,"temp_mean":16.5,"precip":0.000,"snow":0.000,"wind":11.2},
        {"date":"2025-02-10","temp_max":31.5,"temp_min":7.2,"temp_mean":16.9,"precip":0.000,"snow":0.000,"wind":9.8},
        {"date":"2025-02-11","temp_max":22.8,"temp_min":-1.8,"temp_mean":11.7,"precip":0.055,"snow":0.358,"wind":10.3},
        {"date":"2025-02-12","temp_max":15.5,"temp_min":-5.6,"temp_mean":3.4,"precip":0.000,"snow":0.000,"wind":10.3},
        {"date":"2025-02-13","temp_max":28.1,"temp_min":3.2,"temp_mean":17.7,"precip":0.732,"snow":5.098,"wind":17.5},
        {"date":"2025-02-14","temp_max":37.2,"temp_min":25.8,"temp_mean":30.7,"precip":0.406,"snow":2.783,"wind":11.0},
        {"date":"2025-02-15","temp_max":26.0,"temp_min":12.6,"temp_mean":21.1,"precip":0.220,"snow":1.543,"wind":11.7},
        {"date":"2025-02-16","temp_max":32.8,"temp_min":17.0,"temp_mean":26.7,"precip":0.224,"snow":1.571,"wind":10.0},
        {"date":"2025-02-17","temp_max":35.3,"temp_min":20.6,"temp_mean":27.3,"precip":0.106,"snow":0.744,"wind":8.5},
        {"date":"2025-02-18","temp_max":30.0,"temp_min":16.0,"temp_mean":22.6,"precip":0.028,"snow":0.165,"wind":11.8},
        {"date":"2025-02-19","temp_max":36.8,"temp_min":15.9,"temp_mean":25.3,"precip":0.016,"snow":0.083,"wind":11.7},
        {"date":"2025-02-20","temp_max":31.3,"temp_min":24.5,"temp_mean":27.3,"precip":0.228,"snow":1.571,"wind":6.4},
        {"date":"2025-02-21","temp_max":36.2,"temp_min":13.8,"temp_mean":24.1,"precip":0.000,"snow":0.000,"wind":5.9},
        {"date":"2025-02-22","temp_max":41.9,"temp_min":13.4,"temp_mean":25.5,"precip":0.000,"snow":0.000,"wind":7.9},
        {"date":"2025-02-23","temp_max":45.8,"temp_min":21.0,"temp_mean":33.5,"precip":0.000,"snow":0.000,"wind":8.6},
        {"date":"2025-02-24","temp_max":50.4,"temp_min":31.8,"temp_mean":39.7,"precip":0.000,"snow":0.000,"wind":11.7},
        {"date":"2025-02-25","temp_max":42.5,"temp_min":18.9,"temp_mean":32.6,"precip":0.004,"snow":0.028,"wind":15.0},
        {"date":"2025-02-26","temp_max":35.5,"temp_min":17.0,"temp_mean":24.3,"precip":0.000,"snow":0.000,"wind":12.5},
        {"date":"2025-02-27","temp_max":47.5,"temp_min":16.1,"temp_mean":30.5,"precip":0.000,"snow":0.000,"wind":5.1},
        {"date":"2025-02-28","temp_max":51.0,"temp_min":23.7,"temp_mean":36.0,"precip":0.000,"snow":0.000,"wind":6.6},
        {"date":"2025-03-01","temp_max":53.4,"temp_min":24.1,"temp_mean":37.5,"precip":0.000,"snow":0.000,"wind":5.1},
        {"date":"2025-03-02","temp_max":49.0,"temp_min":28.9,"temp_mean":37.9,"precip":0.028,"snow":0.193,"wind":10.9},
        {"date":"2025-03-03","temp_max":33.4,"temp_min":21.5,"temp_mean":27.4,"precip":0.161,"snow":1.130,"wind":10.5},
        {"date":"2025-03-04","temp_max":37.7,"temp_min":21.6,"temp_mean":29.3,"precip":0.122,"snow":0.799,"wind":10.8},
        {"date":"2025-03-05","temp_max":40.9,"temp_min":22.4,"temp_mean":30.1,"precip":0.465,"snow":3.252,"wind":10.7},
        {"date":"2025-03-06","temp_max":34.3,"temp_min":23.3,"temp_mean":30.5,"precip":1.303,"snow":9.122,"wind":13.7},
        {"date":"2025-03-07","temp_max":29.2,"temp_min":20.6,"temp_mean":25.2,"precip":0.087,"snow":0.579,"wind":8.6},
        {"date":"2025-03-08","temp_max":40.2,"temp_min":17.0,"temp_mean":25.9,"precip":0.000,"snow":0.000,"wind":10.8},
        {"date":"2025-03-09","temp_max":49.8,"temp_min":18.8,"temp_mean":32.2,"precip":0.000,"snow":0.000,"wind":8.9},
        {"date":"2025-03-10","temp_max":48.1,"temp_min":23.6,"temp_mean":34.3,"precip":0.000,"snow":0.000,"wind":10.9},
        {"date":"2025-03-11","temp_max":46.3,"temp_min":21.5,"temp_mean":33.2,"precip":0.000,"snow":0.000,"wind":13.2},
        {"date":"2025-03-12","temp_max":43.1,"temp_min":20.9,"temp_mean":32.7,"precip":0.000,"snow":0.000,"wind":16.7},
        {"date":"2025-03-13","temp_max":40.7,"temp_min":25.9,"temp_mean":32.7,"precip":0.378,"snow":2.646,"wind":20.6},
        {"date":"2025-03-14","temp_max":30.6,"temp_min":19.5,"temp_mean":24.6,"precip":0.154,"snow":1.047,"wind":9.0},
        {"date":"2025-03-15","temp_max":29.5,"temp_min":14.9,"temp_mean":22.7,"precip":0.256,"snow":1.791,"wind":12.1},
        {"date":"2025-03-16","temp_max":42.5,"temp_min":15.3,"temp_mean":30.2,"precip":0.000,"snow":0.000,"wind":16.0},
        {"date":"2025-03-17","temp_max":45.6,"temp_min":30.9,"temp_mean":36.7,"precip":0.004,"snow":0.028,"wind":18.6},
        {"date":"2025-03-18","temp_max":30.8,"temp_min":16.2,"temp_mean":23.7,"precip":0.591,"snow":4.134,"wind":16.2},
        {"date":"2025-03-19","temp_max":33.0,"temp_min":8.9,"temp_mean":21.3,"precip":0.000,"snow":0.000,"wind":7.4},
        {"date":"2025-03-20","temp_max":38.7,"temp_min":17.0,"temp_mean":26.1,"precip":0.000,"snow":0.000,"wind":11.8},
        {"date":"2025-03-21","temp_max":40.4,"temp_min":19.1,"temp_mean":29.8,"precip":0.106,"snow":0.744,"wind":11.2},
        {"date":"2025-03-22","temp_max":41.3,"temp_min":27.9,"temp_mean":34.0,"precip":0.173,"snow":1.185,"wind":11.7},
        {"date":"2025-03-23","temp_max":45.8,"temp_min":24.7,"temp_mean":34.2,"precip":0.000,"snow":0.000,"wind":10.8},
        {"date":"2025-03-24","temp_max":51.7,"temp_min":31.1,"temp_mean":39.9,"precip":0.000,"snow":0.000,"wind":11.6},
        {"date":"2025-03-25","temp_max":54.9,"temp_min":32.8,"temp_mean":42.6,"precip":0.000,"snow":0.000,"wind":9.4},
        {"date":"2025-03-26","temp_max":60.6,"temp_min":36.1,"temp_mean":46.1,"precip":0.000,"snow":0.000,"wind":8.2},
        {"date":"2025-03-27","temp_max":58.6,"temp_min":34.5,"temp_mean":45.6,"precip":0.000,"snow":0.000,"wind":18.6},
        {"date":"2025-03-28","temp_max":49.4,"temp_min":30.5,"temp_mean":39.2,"precip":0.157,"snow":0.992,"wind":11.7},
        {"date":"2025-03-29","temp_max":42.9,"temp_min":28.6,"temp_mean":34.7,"precip":0.287,"snow":1.984,"wind":8.1},
        {"date":"2025-03-30","temp_max":42.2,"temp_min":23.5,"temp_mean":32.6,"precip":0.071,"snow":0.496,"wind":9.7},
        {"date":"2025-03-31","temp_max":44.7,"temp_min":27.3,"temp_mean":34.9,"precip":0.693,"snow":4.823,"wind":17.1}
    ]
    
    df = pd.DataFrame(data)
    df.columns = ['DATE', 'TEMP_MAX_F', 'TEMP_MIN_F', 'TEMP_MEAN_F', 'PRECIPITATION_INCHES', 'SNOWFALL_INCHES', 'WIND_SPEED_MAX_KMH']
    df['DATE'] = pd.to_datetime(df['DATE'])
    df['MONTH'] = df['DATE'].dt.strftime('%B')
    df['LOCATION'] = 'Park City, UT'
    return df

df = load_weather_data()

# Sidebar filters
with st.sidebar:
    st.header("Filters")
    
    months = df['MONTH'].unique().tolist()
    selected_months = st.multiselect(
        "Select Months",
        options=months,
        default=months
    )
    
    temp_range = st.slider(
        "Temperature Range (°F)",
        min_value=int(df['TEMP_MIN_F'].min()),
        max_value=int(df['TEMP_MAX_F'].max()),
        value=(int(df['TEMP_MIN_F'].min()), int(df['TEMP_MAX_F'].max()))
    )
    
    show_snow_days_only = st.checkbox("Show snow days only")

# Filter data
filtered_df = df[df['MONTH'].isin(selected_months)]
filtered_df = filtered_df[
    (filtered_df['TEMP_MIN_F'] >= temp_range[0]) & 
    (filtered_df['TEMP_MAX_F'] <= temp_range[1])
]
if show_snow_days_only:
    filtered_df = filtered_df[filtered_df['SNOWFALL_INCHES'] > 0]

# KPI metrics
total_snow = filtered_df['SNOWFALL_INCHES'].sum()
avg_temp = filtered_df['TEMP_MEAN_F'].mean()
coldest_day = filtered_df.loc[filtered_df['TEMP_MIN_F'].idxmin()] if len(filtered_df) > 0 else None
snowiest_day = filtered_df.loc[filtered_df['SNOWFALL_INCHES'].idxmax()] if len(filtered_df) > 0 else None

with st.container(horizontal=True):
    st.metric(
        "Total Snowfall",
        f"{total_snow:.1f}\"",
        help="Total inches of snow",
        border=True
    )
    st.metric(
        "Avg Temperature",
        f"{avg_temp:.1f}°F",
        help="Average daily mean temperature",
        border=True
    )
    st.metric(
        "Days Shown",
        f"{len(filtered_df)}",
        help="Number of days matching filters",
        border=True
    )
    if coldest_day is not None:
        st.metric(
            "Coldest Day",
            f"{coldest_day['TEMP_MIN_F']:.1f}°F",
            help=f"{coldest_day['DATE'].strftime('%b %d')}",
            border=True
        )

# Charts row
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.subheader("Temperature Trends")
        
        temp_chart = alt.Chart(filtered_df).mark_area(
            opacity=0.3,
            color='steelblue'
        ).encode(
            x=alt.X('DATE:T', title='Date'),
            y=alt.Y('TEMP_MIN_F:Q', title='Temperature (°F)'),
            y2='TEMP_MAX_F:Q'
        ) + alt.Chart(filtered_df).mark_line(
            color='steelblue',
            strokeWidth=2
        ).encode(
            x='DATE:T',
            y=alt.Y('TEMP_MEAN_F:Q', title='Temperature (°F)')
        )
        
        st.altair_chart(temp_chart, use_container_width=True)

with col2:
    with st.container(border=True):
        st.subheader("Daily Snowfall")
        
        snow_chart = alt.Chart(filtered_df).mark_bar(
            color='lightblue'
        ).encode(
            x=alt.X('DATE:T', title='Date'),
            y=alt.Y('SNOWFALL_INCHES:Q', title='Snowfall (inches)'),
            tooltip=[
                alt.Tooltip('DATE:T', title='Date', format='%b %d'),
                alt.Tooltip('SNOWFALL_INCHES:Q', title='Snow', format='.1f')
            ]
        )
        
        st.altair_chart(snow_chart, use_container_width=True)

# Monthly summary
with st.container(border=True):
    st.subheader("Monthly Summary")
    
    monthly_stats = filtered_df.groupby('MONTH').agg({
        'TEMP_MAX_F': 'mean',
        'TEMP_MIN_F': 'mean',
        'TEMP_MEAN_F': 'mean',
        'SNOWFALL_INCHES': 'sum',
        'PRECIPITATION_INCHES': 'sum'
    }).round(1)
    
    monthly_stats.columns = ['Avg High (°F)', 'Avg Low (°F)', 'Avg Temp (°F)', 'Total Snow (in)', 'Total Precip (in)']
    
    # Reorder months
    month_order = ['January', 'February', 'March']
    monthly_stats = monthly_stats.reindex([m for m in month_order if m in monthly_stats.index])
    
    st.dataframe(
        monthly_stats,
        use_container_width=True,
        column_config={
            'Total Snow (in)': st.column_config.NumberColumn(format="%.1f"),
            'Total Precip (in)': st.column_config.NumberColumn(format="%.2f"),
        }
    )

# Best ski days
with st.container(border=True):
    st.subheader("Best Ski Days")
    st.caption("Days with significant snowfall and moderate winds")
    
    ski_days = filtered_df[
        (filtered_df['SNOWFALL_INCHES'] >= 2) & 
        (filtered_df['WIND_SPEED_MAX_KMH'] < 20)
    ].sort_values('SNOWFALL_INCHES', ascending=False)
    
    if len(ski_days) > 0:
        st.dataframe(
            ski_days[['DATE', 'SNOWFALL_INCHES', 'TEMP_MAX_F', 'TEMP_MIN_F', 'WIND_SPEED_MAX_KMH']],
            column_config={
                'DATE': st.column_config.DateColumn('Date', format='MMM DD, YYYY'),
                'SNOWFALL_INCHES': st.column_config.NumberColumn('Snowfall', format='%.1f"'),
                'TEMP_MAX_F': st.column_config.NumberColumn('High', format='%.0f°F'),
                'TEMP_MIN_F': st.column_config.NumberColumn('Low', format='%.0f°F'),
                'WIND_SPEED_MAX_KMH': st.column_config.NumberColumn('Wind', format='%.0f km/h'),
            },
            hide_index=True,
            use_container_width=True
        )
    else:
        st.info("No ideal ski days found with current filters")

# Raw data expander
with st.expander("View Raw Data"):
    st.dataframe(
        filtered_df,
        column_config={
            'DATE': st.column_config.DateColumn('Date', format='MMM DD, YYYY'),
            'LOCATION': None,
        },
        hide_index=True,
        use_container_width=True
    )
