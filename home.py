import streamlit as st
# smth recommended by ai to create a background because streamlit doesnt support that
import base64

# setting up the file
st.set_page_config(page_title="JOKOWAY", page_icon="📍", layout="centered")

# Initialize Page State as home
if 'page' not in st.session_state:
    st.session_state['page'] = 'home'
#function for profile image, recommended by AI
def get_base64_image(image_file):
    try:
        with open(image_file, "rb") as f:
            data = f.read()
        return base64.b64encode(data).decode()
    except FileNotFoundError:
        return None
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

    #Check if the user has searched for something
    if 'current_search' in st.session_state and st.session_state['current_search']:

        search_term = st.session_state['current_search'].upper()  # converts to uppercase
        if search_term == "N24":
            st.success(f"📍 Found {search_term}: Lecture Halls")
            # kinda accurate n24 location
            st.map({'lat': [1.5644], 'lon': [103.6378]})

        elif search_term == "D06":
            st.success(f"📍 Found {search_term}: Civil Engineering")
            # tries to show d06 location, inaccurate
            st.map({'lat': [1.5583], 'lon': [103.6422]})

        elif search_term == "LIBRARY":
            st.success(f"📍 Found {search_term}: Sultanah Zanariah Library")
            st.map({'lat': [1.5600], 'lon': [103.6350]})

        else:
            st.warning(f"Could not find location: {search_term}")
            # default map since cant put everything in database
            st.map({'lat': [1.5600], 'lon': [103.6380]})

    else:
        # If they opened the map without searching
        st.info("Search for a room on the Home screen to see it here.")
        st.map({'lat': [1.5600], 'lon': [103.6380]})  # Default map
# profile page
elif st.session_state['page'] == 'profile':

    # prof pic
    profile_pic_b64 = get_base64_image('profile_pic.jpeg')
    img_src = f"data:image/jpg;base64,{profile_pic_b64}" if profile_pic_b64 else "https://via.placeholder.com/150"

    #profile card html
    html_lines = [
        "<div style='background-color: white; border-radius: 30px; padding: 40px 30px; margin: 20px auto 20px auto; width: 95%; max-width: 400px; box-shadow: 0 10px 25px rgba(0,0,0,0.3); text-align: center; font-family: sans-serif; color: #333;'>",
        f"<h2 style='margin-top: 0; margin-bottom: 20px; color: #333;'>Profile</h2>",
        f"<img src='{img_src}' style='border-radius: 25px; width: 150px; height: 180px; object-fit: cover; margin-bottom: 20px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);'>",
        "<h1 style='margin-bottom: 5px; font-size: 2em; color: #000;'>Zig Sevyn</h1>",
        "<p style='color: #666; margin: 5px 0;'>Faculty of Computing</p>",
        "<p style='margin: 15px 0; font-weight: bold; font-size: 1.1em; color: #333;'>A23CS8012<br>SECJH</p>",
        "<p style='color: #999; font-size: 0.9em; margin-top: 25px; margin-bottom: 0px;'>142 Locations Visited | 8 Saved Routes</p>",
        "</div>"
    ]
    st.markdown("".join(html_lines), unsafe_allow_html=True)

    # buttons
    st.write("")
    if st.button("🖤 Favorites", use_container_width=True):
        st.session_state['page'] = 'favorites'
        st.rerun()
    st.write("")
    if st.button("🕒 Recent", use_container_width=True):
        st.session_state['page'] = 'recent'
        st.rerun()

    st.write("")  # Add a tiny gap
    if st.button("Return Home", type="primary", use_container_width=True):
        st.session_state['page'] = 'home'
        st.rerun()
#end profile page
# buses page
elif st.session_state['page'] == 'busScheduel':
    st.markdown("<h2 style='color: white; text-align: center; margin-bottom: 20px;'>Live Bus Schedule</h2>",
                unsafe_allow_html=True)

    buses = [
        {"name": "H Bus", "location": "Centre Point", "eta": "12 min"},
        {"name": "C1 Bus", "location": "KDOJ", "eta": "5 min"},
        {"name": "C2 Bus", "location": "Library", "eta": "Arriving"},
        {"name": "C3 Bus", "location": "Tingarukan Ilmu", "eta": "15 min"},
        {"name": "B1 Bus", "location": "KTDI", "eta": "Arriving"},
        {"name": "B2 Bus", "location": "Centre Point", "eta": "1 min"},
        {"name": "B3 Bus", "location": "N24 Bus Stop", "eta": "Arriving"},
        {"name": "G Bus", "location": "FKE Loop", "eta": "20 min"}
    ]

    html_content = "<div style='background-color: white; border-radius: 20px; padding: 20px; box-shadow: 0 4px 8px rgba(0,0,0,0.2); color: black; font-family: sans-serif;'>"

    html_content += """
    <div style='display: flex; border-bottom: 2px solid #eee; padding-bottom: 10px; margin-bottom: 15px; font-weight: bold; color: #555;'>
        <div style='flex: 1;'>Bus</div>
        <div style='flex: 2;'>Current Location</div>
        <div style='flex: 1; text-align: right;'>ETA</div>
    </div>
    """


    for bus in buses:
        eta_color = "#d9534f" if "min" in bus['eta'] and int(bus['eta'].split()[0]) > 10 else "#5cb85c"
        if bus['eta'] == "Arriving": eta_color = "#5cb85c"

        html_content += f"""
<div style='display: flex; align-items: center; margin-bottom: 15px; border-bottom: 1px solid #f9f9f9; padding-bottom: 5px;'>
    <div style='flex: 1; font-weight: bold;'><span style='font-size: 1.2em;'>🚌</span> {bus['name']}</div>
    <div style='flex: 2; color: #666; font-size: 0.9em;'>{bus['location']}</div>
    <div style='flex: 1; text-align: right; font-weight: bold; color: {eta_color};'>{bus['eta']}</div>
</div>
"""


    html_content += "</div>"

    st.markdown(html_content, unsafe_allow_html=True)
    #enf buses page
    #ai page
elif st.session_state['page'] == 'ai':
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<h2 style='color: white; text-align: center;'>Joko Assistant 🤖</h2>", unsafe_allow_html=True)

    #make the chat if its empty
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Hello Zig! Ask me where to find food or lecture halls."}
        ]

  #chat history
    chat_container = st.container()
    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    #chat input
    with st.form(key="chat_form", clear_on_submit=True):
        user_input = st.text_input("Ask something...", placeholder="Where is N24? I am hungry...")
        submit_button = st.form_submit_button("Send 🚀", type="primary", use_container_width=True)

    if submit_button and user_input:
        # user message
        st.session_state.messages.append({"role": "user", "content": user_input})

        # unknown response
        response = "I'm not sure about that yet."
        msg = user_input.lower()

        if "n24" in msg:
            response = "N24 is located on the road Lingkaran Ilmu, right across from UTM digital."
        elif "food" in msg or "hungry" in msg:
            response = "You should check out Meranti or Arked Cengal! Meranti is located at Jalan Meranti right behind the centre point!\n While Arked Cengal is located at Jalan cengal"
        elif "library" in msg:
            response = "The Sultanah Zanariah Library is in the center of campus."
        elif "bus" in msg:
            response = "Check the Bus Schedule page for live updates."
        elif "d06" in msg:
            response = "D06 is on the same path as the H Bus, you can use the hourly H Bus to get there, or follow its path via walking!"
        elif "p19a" in msg:
            response = "You can go to p19a by following the road Jalan Amal or the road Lingarkan Ilmu"
        elif "mpk1" in msg:
            response = "MPK1 is located on the 5th floor of N28, if you climb up the stairs or use the elevator, heading immedietly right will lead you to the class!"
        elif "bk1" in msg:
            response = "bk1 is located on the 1st floor of N28, if you enter the building from the main entrance, turning left will lead you to a narrow hallway, Bilik Kuliah 1 should be in that hall on your left!"
        #caused issues.


        # Add Assistant Message
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()

    #home button
    st.markdown("<hr>", unsafe_allow_html=True)
    if st.button("Return Home", key="ai_home", use_container_width=True):
        st.session_state['page'] = 'home'
        st.rerun()

    # Extra space so the navbar doesn't cover the last message
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    #end ai page
    #start faves
elif st.session_state['page'] == 'favorites':
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<h2 style='color: white; text-align: center;'>Saved Locations</h2>", unsafe_allow_html=True)

    # list for places
    st.markdown("""
    <div style='background-color: white; border-radius: 20px; padding: 20px; color: #333; font-family: sans-serif;'>
        <div style='padding: 15px; border-bottom: 1px solid #eee;'>
            📍 Faculty of Computing <b>N24</b>
        </div>
        <div style='padding: 15px; border-bottom: 1px solid #eee;'>
            🍔 Meranti Food Court
        </div>
        <div style='padding: 15px;'>
            🍽️ Arked Cengal
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("") # small space maker
    if st.button("Return Home", key="fav_home", type="primary", use_container_width=True):
        st.session_state['page'] = 'home'
        st.rerun()
#end faves
#start recents
elif st.session_state['page'] == 'recent':
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<h2 style='color: white; text-align: center;'>Recent History</h2>", unsafe_allow_html=True)

    # simple vists list
    st.markdown("""
    <div style='background-color: white; border-radius: 20px; padding: 20px; color: #333; font-family: sans-serif;'>
        <div style='padding: 15px; border-bottom: 1px solid #eee;'>
            🛣️ Lingkaran Ilmu
        </div>
        <div style='padding: 15px; border-bottom: 1px solid #eee;'>
            🛣️ Jalan Maktab
        </div>
        <div style='padding: 15px; border-bottom: 1px solid #eee;'>
            🛣️ Persiaran Resak
        </div>
        <div style='padding: 15px;'>
            🛣️ Jalan Pontian
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("") # add small space
    if st.button("Return Home", key="recent_home", type="primary", use_container_width=True):
        st.session_state['page'] = 'home'
        st.rerun()
#end recents
# nav bar
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    # Key change: "🏠\nHome"
    if st.button("🏠\nHome"):
        navigate_to('home')
with col2:
    if st.button("🗺️\nMap"):
        navigate_to('map')
with col3:
    if st.button("👤\nUser"):
        navigate_to('profile')
with col4:
    if st.button("🚌\nBus"):
        navigate_to('busScheduel')
with col5:
    if st.button("🤖\nAI"):
        navigate_to('ai')

# mobile css update
st.markdown("""
<style>
    div[data-testid="stHorizontalBlock"]:last-of-type {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: white;
        z-index: 999;
        padding: 5px 0; /* Reduced padding */

        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important; /* Stop wrapping/stacking */
        justify-content: space-evenly;

        border-top-left-radius: 20px;
        border-top-right-radius: 20px;
        box-shadow: 0px -2px 10px rgba(0,0,0,0.1);
    }

    div[data-testid="stHorizontalBlock"]:last-of-type > div[data-testid="stColumn"] {
        flex: 1 !important; 
        min-width: 0 !important; 
    }

    div[data-testid="stHorizontalBlock"]:last-of-type button {
        background-color: transparent;
        border: none;
        color: black;
        font-size: 10px !important; 
        line-height: 1.2 !important; 
        height: auto !important; 
        padding: 5px !important;
        margin: 0 !important;
        width: 100%;
    }

    div[data-testid="stHorizontalBlock"]:last-of-type button:hover {
        background-color: #f0f0f0;
        border-radius: 10px;
    }

    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)
