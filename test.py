# from tools.tavily_tool import tavily_search

# res = tavily_search("Best hotels in India")
# print(res)

# from tools.flight_tool import search_flights

# res = search_flights("Plan a 7 days Japan trip from India")

# print(res)

from backend import run_travel_agent

user_input = input("Enter Travel request:  ")

response = run_travel_agent(
    user_input = user_input,
    thread_id = "test_user"
)
print("Final response: \n")

print(response["answer"])