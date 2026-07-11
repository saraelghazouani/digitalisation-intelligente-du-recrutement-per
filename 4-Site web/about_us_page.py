import streamlit as st

hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

def main():
    st.title("About Us")
    st.write("""
    This is the About Us page.
    You can add information about the company here.
    """)

if __name__ == "__main__":
    main() 
