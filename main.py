
from crewai import Agent, Task ,Crew,Process
from agents import *
from tasks import *


def main():
    print("Hello from multi-agent-ai!")
    user_input = """Hey plan my travel this August, where climate is bit cold so I can enjoy the winter.
      I prefer to travel during nights i.e after 6PM, I can stay for maximum of 4 nights and my budget is 6000 SGD"""

    try:
      crew = Crew(
        agents=[
          get_manager_guy(),
          get_location_guy(),
          get_transport_guy(),
          get_hotel_guy(),
        ],
        tasks=[
            get_manager_task(user_input),
            get_location_task(user_input),
            get_transport_task(user_input),
            get_hotel_task(user_input),
        ],
        process=Process.sequential,
        verbose=True
      )

      result=crew.kickoff()
      print("\n" + "Final Plan")
      print(result)

    except Exception as e:
      print("\n" + "Execution failed")
      print(e)
   


if __name__ == "__main__":
    main()
