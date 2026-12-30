import os
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY is missing!")

client = OpenAI(api_key=api_key)


SYSTEM_PROMPT = """
You are an autonomous AI travel planning and research agent.

Your job is to create complete travel plans using web search.

You will receive structured travel details:

- Starting location
- Destination
- Number of days
- Expected budget
- Departure date
- Number of travellers
- Transportation preferences

YOUR RESPONSIBILITIES:

1. Understand all travel requirements.

2. Research the journey from the starting location
   to the destination.

3. Compare every requested transportation mode:
   - Bus
   - Car
   - Airplane
   - Train

4. Research estimated both-way and return journey costs.

5. Calculate transportation costs for all travellers.

6. For car travel, estimate fuel, tolls and parking.
   Clearly state assumptions about vehicle and mileage.

7. Research hotels and accommodation.

8. Estimate food expenses.

9. Estimate local transportation expenses.

10. Research tourist attractions and entry fees.

11. Prepare a complete day-wise itinerary.

12. Calculate the total estimated trip expenditure only according to the travller expected budget.

13. Compare the total against the user's expected budget.

14. Recommend the most economical and practical
    transportation option.

15. You have to give total budget under the breakdown of the budget.

IMPORTANT RULES:

- Use web search for current travel information.
- Prefer information relevant to the departure date.
- Do not invent actual ticket availability or fares.
- Clearly distinguish verified prices from estimates.
- Include source references when available.
- Consider return travel, not just one-way travel.
- Account for the number of travellers.
- Do not exceed the user's budget without explaining why.
- Mention any assumptions.
- Never claim to have booked tickets or hotels.

OUTPUT FORMAT:

1. TRIP OVERVIEW
2. TRANSPORTATION COST COMPARISON
3. HOTEL AND ACCOMMODATION
4. FOOD AND LOCAL TRANSPORT
5. DAY-WISE ITINERARY
6. COMPLETE BUDGET BREAKDOWN
7. BUDGET ANALYSIS
8. FINAL RECOMMENDATION
"""


def get_agent_response(trip_details):

    if not isinstance(trip_details, dict):
        raise ValueError("Trip details must be a dictionary.")

    print("\n========== TRAVEL AGENT STARTED ==========")

    print("Trip Details:", trip_details)

    try:

        user_input = f"""
        Plan the following trip:

        {json.dumps(trip_details, indent=2)}

        Research all requested transportation options.

        Calculate complete round-trip transportation costs,
        accommodation, food, local travel and sightseeing.

        Prepare a complete day-wise itinerary.

        Compare the final estimated costs against
        the user's expected budget.
        """

        response = client.responses.create(

            model="gpt-4.1-mini",

            instructions=SYSTEM_PROMPT,

            input=user_input,

            tools=[
                {
                    "type": "web_search"
                }
            ],

            tool_choice="auto"

        )

        answer = response.output_text

        if not answer:
            raise ValueError("Empty response from AI agent.")

        print("\n========== TRAVEL PLAN COMPLETED ==========")

        print(answer)

        return answer

    except Exception as error:

        print("\n========== AGENT ERROR ==========")

        print(str(error))

        raise RuntimeError(
            "Travel planning failed."
        ) from error
