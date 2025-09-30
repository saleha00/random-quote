import streamlit as st
import random

# Page setup
st.set_page_config(page_title="Random Quote Generator", page_icon="💡")
st.title("💡 Random Quote Generator")

# List of quotes
quotes = [
    "The best way to get started is to quit talking and begin doing.",
    "Don’t let yesterday take up too much of today.",
    "It’s not whether you get knocked down, it’s whether you get up.",
    "If you are working on something exciting, it will keep you motivated.",
    "Success doesn’t just find you. You have to go out and get it.",
    "Great things never come from comfort zones.",
    "Push yourself, because no one else is going to do it for you.",
    "Dream it. Wish it. Do it.",
    "Success is not for the lazy.",
    "The harder you work for something, the greater you’ll feel when you achieve it."
]

# Button to generate quote
if st.button("Generate Quote ✨"):
    st.success(random.choice(quotes))
