import streamlit as st
# smth recommended by ai to create a background because streamlit doesnt support that
import base64

# 1. SETUP
st.set_page_config(page_title="JOKOWAY", page_icon="📍", layout="centered")

# Initialize Page State as home
if 'page' not in st.session_state:
    st.session_state['page'] = 'home'


# create background function
def set_background(image_file):
    try:
        with open(image_file, "rb") as f:
            data = f.read()
        bin_str = base64.b64encode(data).decode()

        css = f'''
        <style>
        .stApp {{
            /* We add a black layer (0.6 opacity) on top of the image */
            background-image: linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.6)), url("data:image/png;base64,{bin_str}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        '''
        st.markdown(css, unsafe_allow_html=True)
    except FileNotFoundError:
        pass

set_background('background.jpg')

def navigate_to(page):
    st.session_state['page'] = page
    st.rerun()

st.markdown("<div style='padding-bottom: 5rem;'>", unsafe_allow_html=True)

if st.session_state['page'] == 'home':
    st.markdown("<br><br><br><br>", unsafe_allow_html=True)
    st.markdown("<h1 style='color: white; text-align: center; text-shadow: 2px 2px 4px #000000;'>JOKOWAY</h1>",
                unsafe_allow_html=True)
    st.markdown("<p style='color: white; text-align: center;'>UTM Navigation Assistant</p>", unsafe_allow_html=True)

    query = st.text_input("Find a room", placeholder="Type N24, D06...", label_visibility="collapsed")
    if st.button("🔍 Search", type="primary"):
        st.session_state['current_search'] = query
        navigate_to('map')

#map page
elif st.session_state['page'] == 'map':
    st.markdown("<h2 style='color: white; text-align: center;'>Campus Map</h2>", unsafe_allow_html=True)

    # 1. Check if the user has searched for something
    if 'current_search' in st.session_state and st.session_state['current_search']:

        search_term = st.session_state['current_search'].upper()  # Convert to uppercase (n24 -> N24)

        # --- YOUR LOGIC HERE ---
        if search_term == "N24":
            st.success(f"📍 Found {search_term}: Lecture Halls")
            # Show specific coordinates for N24
            st.map({'lat': [1.5644], 'lon': [103.6378]})

        elif search_term == "D06":
            st.success(f"📍 Found {search_term}: Civil Engineering")
            # Show specific coordinates for D06
            st.map({'lat': [1.5583], 'lon': [103.6422]})

        elif search_term == "LIBRARY":
            st.success(f"📍 Found {search_term}: Sultanah Zanariah Library")
            st.map({'lat': [1.5600], 'lon': [103.6350]})

        else:
            st.warning(f"Could not find location: {search_term}")
            # Show a default view (e.g., Center of UTM)
            st.map({'lat': [1.5600], 'lon': [103.6380]})

    else:
        # If they opened the map without searching
        st.info("Search for a room on the Home screen to see it here.")
        st.map({'lat': [1.5600], 'lon': [103.6380]})  # Default map
# profile page
elif st.session_state['page'] == 'profile':
    st.markdown("<h2 style='color: white; text-align: center;'>Profile</h2>", unsafe_allow_html=True)
    st.write("User Settings here.")
# buses page
elif st.session_state['page'] == 'busScheduel':
    st.markdown("<h2 style='color: white; text-align: center; margin-bottom: 20px;'>Live Bus Schedule</h2>",
                unsafe_allow_html=True)

    buses = [
        {"name": "H Bus", "location": "Centre Point", "eta": "12 min"},
        {"name": "P Bus", "location": "KDOJ", "eta": "5 min"},
        {"name": "C Bus", "location": "Library", "eta": "Arriving"},
        {"name": "G Bus", "location": "FKE Loop", "eta": "20 min"}
    ]

    # --- THE FIX: We build the string carefully to avoid Streamlit thinking it's code ---

    # 1. Start the Card
    html_content = "<div style='background-color: white; border-radius: 20px; padding: 20px; box-shadow: 0 4px 8px rgba(0,0,0,0.2); color: black; font-family: sans-serif;'>"

    # 2. Add the Header Row
    html_content += """
    <div style='display: flex; border-bottom: 2px solid #eee; padding-bottom: 10px; margin-bottom: 15px; font-weight: bold; color: #555;'>
        <div style='flex: 1;'>Bus</div>
        <div style='flex: 2;'>Current Location</div>
        <div style='flex: 1; text-align: right;'>ETA</div>
    </div>
    """

    # 3. Add the Rows
    for bus in buses:
        eta_color = "#d9534f" if "min" in bus['eta'] and int(bus['eta'].split()[0]) > 10 else "#5cb85c"
        if bus['eta'] == "Arriving": eta_color = "#5cb85c"

        # IMPORTANT: No indentation inside this f-string
        html_content += f"""
<div style='display: flex; align-items: center; margin-bottom: 15px; border-bottom: 1px solid #f9f9f9; padding-bottom: 5px;'>
    <div style='flex: 1; font-weight: bold;'><span style='font-size: 1.2em;'>🚌</span> {bus['name']}</div>
    <div style='flex: 2; color: #666; font-size: 0.9em;'>{bus['location']}</div>
    <div style='flex: 1; text-align: right; font-weight: bold; color: {eta_color};'>{bus['eta']}</div>
</div>
"""

    # 4. Close the Card
    html_content += "</div>"

    st.markdown(html_content, unsafe_allow_html=True)
elif st.session_state['page'] == 'AI':
    st.markdown("<h2 style='color: white; text-align: center;'>Profile</h2>", unsafe_allow_html=True)
    st.write("User Settings here.")

# ==========================================
#           THE STICKY NAVBAR
# ==========================================

# 1. The Buttons
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    if st.button("🏠 Home"): # Shortened labels fit better on mobile
        navigate_to('home')
with col2:
    if st.button("🗺️ Map"):
        navigate_to('map')
with col3:
    if st.button("👤 Profile"):
        navigate_to('profile')
with col4:
    if st.button("🚌 Bus"):
        navigate_to('busScheduel')
with col5:
    if st.button("🤖 AI"):
        navigate_to('AI')

# 2. The CSS Hack
st.markdown("""
<style>
    /* Target the container that holds the columns */
    div[data-testid="stHorizontalBlock"]:last-of-type {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: white;
        z-index: 999;
        padding: 10px 10px 20px 10px;
        border-top-left-radius: 20px;
        border-top-right-radius: 20px;
        box-shadow: 0px -2px 10px rgba(0,0,0,0.1);
        text-align: center;
    }

    /* Style the buttons inside the navbar */
    div[data-testid="stHorizontalBlock"]:last-of-type button {
        background-color: transparent;
        border: none;
        color: black;
        font-size: 14px; /* Slightly smaller font to fit 5 icons */
        transition: 0.3s;
        padding: 0px;
    }

    div[data-testid="stHorizontalBlock"]:last-of-type button:hover {
        background-color: #f0f0f0;
        border-radius: 10px;
    }

    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)