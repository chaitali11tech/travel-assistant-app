import streamlit as st
from google import genai
from dotenv import load_dotenv
import time

load_dotenv()


client = genai.Client()
#st.title(" travel assistant")
import base64


def set_flying_balloon_background(image_path):
    # Read and encode the local image to base64
    with open(image_path, "rb") as img_file:
        encoded_string = base64.b64encode(img_file.read()).decode()

    # Inject CSS for the background and smooth floating/flying animation
    page_bg_css = f"""
    <style>
    /* Keyframes to simulate gentle drifting and ascending flight */
    @keyframes balloonFlight {{
        0% {{
            background-position: 50% 60%;
            background-size: 105% auto;
        }}
        50% {{
            background-position: 52% 40%;
            background-size: 112% auto;
        }}
        100% {{
            background-position: 50% 60%;
            background-size: 105% auto;
        }}
    }}

    /* Apply to the main Streamlit app container */
    [data-testid="stAppViewContainer"] {{
    
        
        background-image: url("data:image/png;base64,{encoded_string}");
        background-repeat: no-repeat;
        background-attachment: fixed;
        background-size: cover;
        
        animation: balloonFlight 25s ease-in-out infinite;
    #     background: rgba(19,41,75,0.78);
    }}
    </style>
    """
    st.markdown(page_bg_css, unsafe_allow_html=True)


# Call the function at the top of your app
set_flying_balloon_background(r"C:\Users\HP\.vscode\GenAI\google_gemini\balloons.jpg")


def home_page():
    
    st.markdown("""
    <style>
    .travel-header {
        background: linear-gradient(135deg, #FBB03B 100%);
        padding: 24px 20px;
        border-radius: 14px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        margin-bottom: 24px;
    }
    .travel-header h1 {
        font-size: 32px;
        margin: 0;
        font-weight: 700;
        letter-spacing: 0.5px;
        color: white;
    }
    .travel-header p {
        font-size: 16px;
        margin: 8px 0 0 0;
        opacity: 0.9;
        color: #FFFFFF;
    }
    </style>

    <div class="travel-header">
        <h1>✈️ AI Travel Assistant</h1>
        <p>Plan your next adventure with custom itineraries powered by Gemini</p>
    </div>
    """, unsafe_allow_html=True)
    with st.container(horizontal_alignment="center"):
         if st.button("PLAN YOUR ITINERARY",type="primary"):
             pass
             st.switch_page(next_page)
    st.markdown(
    """
    <p style="
        text-align: center;
        color: #FFFFFF;
        font-weight: 700;
        font-size: 20px;
        margin-top: 0.4rem;
    ">
        🌍 YOUR PERSONAL TRAVEL ASSISTANT 🌍
    </p>
    """,
    unsafe_allow_html=True,
)
def next_page():
    st.markdown(
    """
    <style>
    /* Make widget labels ("where do you want to go?", "select budget", etc.) semi-bold */
    [data-testid="stWidgetLabel"] p {
        font-weight: 600 !important;
        font-size: 16px !important;
    }

    /* Make radio button options ("family", "friends", "solo") slightly bold */
    [data-testid="stRadio"] label p {
        font-weight: 500 !important;
    }

    /* Make any general markdown/paragraph text slightly bold */
    .stMarkdown p {
        font-weight: 500 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

    location=st.text_input("Where do you want to go?")
    days_nr= st.number_input("How many days is your trip?",min_value=1,max_value=30)
    budget=st.selectbox("Select budget",["luxury","moderate","budgeted"])
    travel_type=st.radio("Who are you travelling with",["family","friends","solo"])
    travel_option=st.radio("How would you like to travel",["railways","flights","roadways"])
    prompt=f"""you are a travel planner user is let say planning a trip to {location} and 
    for{days_nr} days , the person is on budget type{budget} 
    and also travl type {travel_type}plan a trip and means of travel{travel_option}and share answer in bullet format"""
    
    if st.button("plan trip"):
       interaction = client.interactions.create(
            model="gemini-3.5-flash",
            input=prompt
        ) 
       with st.spinner("wait for it...",show_time=True):
            time.sleep(5)
       
       st.markdown("### **HAVE A NICE TRIP!!**")
       st.write(interaction.output_text)
       

home_page=st.Page(home_page,title="🏠",default=True)
next_page=st.Page(next_page,title="itinerary️",icon="🗺️")

pg=st.navigation([home_page,next_page],position="hidden") 
pg.run()           

