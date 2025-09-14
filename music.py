import streamlit as st
import pandas as pd

st.set_page_config(layout="wide") # Sets the app to use the full width of the screen

# --- Helper function to load and preprocess data ---
@st.cache_data
def load_data(file_path):
    """Loads the CSV file, renames columns, and adds a placeholder for cluster labels."""
    try:
        df = pd.read_csv(file_path)
        
        # Rename 'name_song' to 'track_name' for consistency
        if 'name_song' in df.columns:
            df.rename(columns={'name_song': 'track_name'}, inplace=True)
        
        # Ensure 'cluster_label' column exists
        if 'cluster_label' not in df.columns:
            st.error("Error: 'cluster_label' column not found in the CSV file.")
            st.stop()
            
        return df
    
    except FileNotFoundError:
        st.error(f"Error: The file '{file_path}' was not found. Please ensure it is in the same directory.")
        return None

# --- Main application logic ---
st.title("🎶 Song Recommender System")
st.write("Find new songs based on your favorites!")

# Path to your CSV file
file_path = 'amazon_music_with_clusters.csv'

# Load the DataFrame
df = load_data(file_path)

if df is not None:
    # Get a list of unique songs to display in the dropdown
    song_list = df['track_name'].unique().tolist()
    
    # User selects a song from the dropdown menu
    selected_song = st.selectbox(
        'Select a song to get recommendations:',
        options=song_list,
        index=None,  # This makes the dropdown start with a blank selection
        placeholder="Choose a song..."
    )
    
    # Find the cluster for the selected song
    if selected_song:
        # Get the cluster label of the selected song
        song_cluster = df[df['track_name'] == selected_song]['cluster_label'].iloc[0]
        
        st.subheader(f"Recommendations for '{selected_song}'")
        st.write(f"This song belongs to **Cluster {song_cluster}**.")
        
        # Get all songs from the same cluster, excluding the selected song
        recommended_songs = df[(df['cluster_label'] == song_cluster) & (df['track_name'] != selected_song)]
        
        # Display a sample of the recommendations
        if not recommended_songs.empty:
            st.dataframe(
                recommended_songs[['track_name', 'name_artists', 'genres', 'popularity_songs']].head(5),
                hide_index=True  # Hides the default DataFrame index
            )
        else:
            st.info(f"No other songs found in Cluster {song_cluster}.")