import streamlit as st
from google import genai
import datetime
import os
from dotenv import load_dotenv
from itinerary_pdf import generate_markdown_clean_pdf
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

st.title('AI Travel Planner - Plan Your Perfect Trip with AI')

with st.form('travel_form'):
    destination = st.text_input('Enter your travel destination:', placeholder='e.g., Paris, France')
    starting_date = st.date_input('Enter your starting travel date:', min_value=datetime.date.today())
    ending_date = st.date_input('Enter your ending travel date:', min_value=starting_date)
    num_of_travelers = st.number_input('Enter number of travelers:', min_value=1, step=1)
    interests = st.text_area('Enter your interests (e.g., museums, hiking, food):')
    budget = st.number_input('Enter your budget (e.g., Rs 1000):', min_value=0, step=100)
    submit_button = st.form_submit_button('Plan My Trip', type='primary')

if(submit_button):
    if not all([destination, starting_date, ending_date, interests, budget]):
        st.error('Please fill in all the fields.')
    else:
        with st.spinner('Creating your travel plan...'):
            # prompt = f"Create a detailed travel itinerary for a trip to {destination} from {starting_date} to {ending_date}. The traveler is interested in {interests} and has a budget of Rs {budget}. Include daily activities, dining options, and estimated costs."
            prompt = f"""
            Create a detailed daily trevel itinerary with the following details:
            Destination to visit: {destination}
            Starting Date of trip: {starting_date}
            Ending Date of trip: {ending_date}
            Number of travelers: {num_of_travelers}
            Interests of travelers: {interests}
            Budget of travelers: Rs {budget}

            Please provide a day-by day itinerary including:
            1. Transportation details
            2. Accommodation options
            3. Key attractions to visit each day
            4. Estimated costs for each activity
            5. Dining recommendations
            6. Any special tips or advice for travelers
            7. Local cuisine recommendations
            Ensure the itinerary is well-structured and easy to follow.
            """


        #     response = client.models.generate_content(
        #         model="gemini-2.5-flash",
        #         contents=prompt
        #     )
        #     st.success('Your travel plan is ready!')
        #     st.write(response.text)  

        #     pdf_buffer = generate_markdown_styled_pdf(destination, response.text)

        # st.download_button(
        #     label="📄 Download Styled Itinerary as PDF",
        #     data=pdf_buffer,
        #     file_name=f"{destination}_itinerary.pdf",
        #     mime="application/pdf",
        # )
            try:
                # Try generating response from Gemini
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                if not response or not hasattr(response, "text") or not response.text.strip():
                    st.error("⚠️ Unable to generate itinerary. Please try again after some time.")
                else:
                    st.success('Your travel plan is ready!')
                    st.write(response.text)

                    # Generate styled PDF
                    pdf_buffer = generate_markdown_clean_pdf(destination, response.text)

                    # Download button
                    st.download_button(
                        label="📄 Download Itinerary as PDF",
                        data=pdf_buffer,
                        file_name=f"{destination}_itinerary.pdf",
                        mime="application/pdf",
                    )

            except Exception as e:
                st.error("⚠️ Something went wrong while generating your itinerary. Please try again after some time.")

