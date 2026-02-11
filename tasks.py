import os
from dotenv import load_dotenv
from crewai import Agent, Task ,Crew,Process
from crewai.llm import LLM
from agents import *
load_dotenv()

def get_location_task(user_input):
    return Task(
       description=f"""Based on this travel request: "{user_input}"
        Find 2 suitable destinations that match the climate preferences (cold
        Consider that August is winter in the Southern Hemisphere.
        For each destination, provide:
        - City name and country
        - Why it matches the climate preference
        - Brief description of what makes it suitable
        Log your findings clearly for the manager. """,
        agent=get_location_guy(),
        expected_output="List of 2 destinations with city, country, and climate justification"
    )

def get_transport_task(user_input): 
    return Task(
        description=f"""Based on this travel request: "{user_input}" and the destinations found by the Location Expert.
        Find flight options for each destination considering:
        - Preference for night flights (after 6PM departure)
        - Departure from Singapore (Changi Airport)
        - Travel dates in August 2026
        - Budget considerations
        For each destination, provide:
        - Airline name
        - Flight number
        - Route (Changi to destination)
        - Approximate cost in SGD
        - Departure time (preferably after 6PM)
        Log your findings clearly for the manager.""", 
        agent=get_transport_guy(),
        expected_output="Flight details for each destination with airline, flight number, route, cost"
    )


def get_hotel_task(user_input):
    return Task(
        description=f"""Based on this travel request:"{user_input}" and the destinations found by previous agents.
        Find hotel accommodations for each destination considering:
        - 4 nights maximum stay
        - Budget of 6000 SGD total (including flights)
        - Cost-effective options
        For each destination, provide:
        - Hotel name
        - Address
        - Per night cost in SGD
        - Brief description of the hotel
        Log your findings clearly for the manager. """,
        agent=get_hotel_guy(),
        expected_output="Hotel recommendations for each destination with name, address, and per night cost"
    )


def get_manager_task(user_input):
    return Task(
        description=f"""Consolidate all the information from the Location Expert, Transport Expert, and Booking Expert to create a comprehensive travel plan.
        Original request: "{user_input}"
        Create a final recommendation that includes:
        1. Two complete travel options
        2. Each option should include: destination, flight details, hotel details
        3. Total estimated cost for each option
        4. Format the output as requested in the user's example
        Ensure all agent outputs are logged and consolidated
        properly. """,
        agent=get_manager_guy(),
        expected_output="Comprehensive travel plan with 2 complete destination options including all details and costs"
    )