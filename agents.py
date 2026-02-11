import os
from dotenv import load_dotenv
from crewai import Agent, Task ,Crew,Process
from crewai.llm import LLM
load_dotenv()

llm=LLM(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY"),
    #verbose=True
)

def get_location_guy():
    return Agent(
        role= 'Location Expert',
        goal='Find suitable travel destinations based on climate preferences and budget',
        backstory="""You are an expert travel consultant with extensive knowledge of global destinations, climates, and seasonal weather patterns. You specialize in matching travelers with perfect destinations based on their climate preferences and budget. """,
        verbose=True,
        allow_delegation=False,
        llm=llm
    )

def get_transport_guy():
    return Agent(
        role='Transport Expert',
        goal='Find optimal flight options with routes, airlines, and costs',
        backstory="""You are an aviation expert with deep knowledge of flight routes, airlines, scheduling, and pricing. You excel at finding the best flight options that match traveler preferences for timing and budget.""",
        verbose=True,
        allow_delegation=False,
        llm=llm
    )

def get_hotel_guy():
    return Agent(
        role='Hotel Booking Expert',
        goal='Find cost-effective hotels within budget with detailed information',
        backstory="""You are a hotel booking specialist with comprehensive knowledge of accommodations worldwide. You excel at finding the best value hotels that match traveler budgets and preferences.""",
        verbose=True,
        allow_delegation=False,
        llm=llm
    )

def get_manager_guy():
    return Agent(
        role='Travel Planning Manager',
        goal=' Coordinate all agents and consolidate travel recommendations',
        backstory="""You are an experienced travel planning manager who coordinates with various specialists to create comprehensive travel plans. You excel at synthesizing information from multiple experts into coherent, actionable travel recommendations. """,
        verbose=True,
        allow_delegation=True,
    )

