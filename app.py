import streamlit as st 
import pandas as pd

st.header("Worldwide Analysis of Quality of Life and Economic Factors")
st.write("This app enables you to explore the relationships between poverty,life expectancy, and GDP across various countries and years. Use the panels to select options and interact with the data.")

tab1, tab2, tab3 = st.tabs(["Global Overview", "Country Deep Dive", "Data Explorer"])

with tab1:
    st.header("Global Overview")
 

with tab2:
    st.header("Country Deep Dive")
   

with tab3:
    st.header("Data Explorer")
    @st.cache_data()
    def load_data():
        url="https://raw.githubusercontent.com/JohannaViktor/streamlit_practical/refs/heads/main/global_development_data.csv"
        df = pd.read_csv(url)
        return df
    
    
    # Load the data
    try:
        df = load_data()
        st.success("✅ Data loaded successfully!")
    except Exception as e:
        st.error(f"❌ Error loading data: {e}")
        st.stop()
        
    st.subheader("Dataset Information")
    
    # Create three columns to show statistics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Rows", len(df))
    with col2:
        st.metric("Total Columns", len(df.columns))
    with col3:
        st.metric("Countries", df['Entity'].nunique() if 'Entity' in df.columns else "N/A")
    
    # Show the column names
    #st.write("**Column names in dataset:**")
    #st.write(df.columns.tolist())
    
    st.divider()
    
     # st.multiselect() allows users to select multiple options
    st.subheader("Filter by country")
    
    # Get unique country names from the 'Entity' column
    # The 'Entity' column typically contains country names
    all_countries = sorted(df['country'].unique())
    
    # Create the multiselect widget
    # default=all_countries[:5] means show first 5 countries by default
    selected_countries = st.multiselect(
        label="Select one or more countries:",
        options=all_countries,
        default=all_countries[:5]  # Show first 5 countries by default
    )
    
    st.divider()
    
    st.subheader("Filter by Year Range")
    
    # Find min and max year in the dataset
    min_year = int(df['year'].min())
    max_year = int(df['year'].max())
    
    # Create a range slider
    # st.slider() with a tuple as default creates a range slider
    year_range = st.slider(
        label="Select year range:",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),  # Default: show all years
        step=1
    )
    
    st.divider()
        
    st.subheader("Filtered Data")
    
    # Filter by country
    df_filtered = df[df['country'].isin(selected_countries)]
    
    # Filter by year range
    df_filtered = df_filtered[
        (df_filtered['year'] >= year_range[0]) & 
        (df_filtered['year'] <= year_range[1])
    ]
    
    # Show how many rows match the filters
    st.write(f"**Showing {len(df_filtered)} rows** out of {len(df)} total rows")
    
    # Display the filtered data as a table
    st.dataframe(df_filtered, use_container_width=True)
    
    st.divider()
  
st.set_page_config(layout="wide")


