import streamlit as st

st.set_page_config(
    page_title="Upload CV",
    page_icon="c:\\Users\\BOUCHOUATA HANIA\\Downloads\\CV_icon.ico",
    layout="wide",
) 

hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

st.markdown("""
    <style>
        .css-1d391kg {
            background-color: #f0f0f0;
        }
        body {
        background-color: pink;
        }
        
        h1 {
            color: #B0E0E6;
        }

        p {
            color: #BBFFFF;
        }
    </style>
""", unsafe_allow_html=True)

def main():
    st.sidebar.title("Menu")
    if st.sidebar.button("Home"):
        show_home()
    if st.sidebar.button("ᴜᴘʟᴏᴀᴅ  ᴄᴠ"):
        show_prediction_page()
    if st.sidebar.button("About Us"):
        show_about_us()
    if st.sidebar.button("Departments"):
        show_departments()

def show_home():
    st.title("Welcome to Our Company")
    st.write("Navigate through the menu to explore different features.")

def show_prediction_page():
    import SearchCV_site
    SearchCV_site.main()

def show_about_us():
    import about_us_page
    about_us_page.main()

def show_departments():
    import departments_page
    departments_page.main()

if __name__ == "__main__":
    main()
