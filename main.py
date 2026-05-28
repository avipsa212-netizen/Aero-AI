import os
from google import genai
from google.genai import types

client = genai.Client(api_key="YOUR_API_KEY_HERE")

tracker_instructions = """
You are an Aviation Dispatcher. Read the data in 'airport_data.csv'. 
Identify any flights with critical delays or where the pilot is near their max legal hours.
"""

scheduler_instructions = """
You are a Crew Scheduler. Take the delayed flights flagged by the Dispatcher 
and create a text-based plan to replace the timed-out pilots with standby crew.
"""

print("AI Template configured successfully using Google GenAI framework!")