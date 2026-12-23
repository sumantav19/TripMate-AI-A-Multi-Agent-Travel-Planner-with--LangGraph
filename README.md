# TripMate-AI-A-Multi-Agent-Travel-Planner-with--LangGraph

Steps -
 1. Install python version 3.11
        brew install python@3.11

        Add python to environment
        ```
            touch ~/.zshrc # Check if zshrc file exist in  home directory
            echo 'export PATH="$(brew --prefix)/opt/python@3.11/libexec/bin:$PATH"' >> ~/.zshrc
            source ~/.zshrc
        ```

 2. Install Conde - Tool to create python virtual environment
        curl -O https://repo.anaconda.com/miniconda/Miniconda3-latest-MacOSX-arm64.sh

        bash Miniconda3-latest-MacOSX-arm64.sh

        Reopen the terminal to verify conda installation
        ``` 
            conda list 
        ```
 3. create travel virtual environment
        ```
            Accepted terms and condition of conda before creating virtual env
                conda tos accept --override-channels --channel https://repo.anaconda.com/pkgs/main
                conda tos accept --override-channels --channel https://repo.anaconda.com/pkgs/r
            conda create -n travel python=3.11 -y

        ```
 4. Activate the virual environment
        ```
           conda activate travel 
        ```
 5. Install the requirements
        ```
            pip install -r requirements.txt
        ```
 6. Install postgresql@19
    ```
        brew update
        brew install postgresql@19

        Updates on cli post installatioln
            ==> postgresql@19
            This formula has created a default database cluster with:
              initdb --locale=en_US.UTF-8 -E UTF-8 /opt/homebrew/var/postgresql@19

            When uninstalling, some dead symlinks are left behind so you may want to run:
              brew cleanup --prune-prefix

            If the service fails to start with a "postmaster.pid" lock file error after
            an unclean shutdown, and no postgres is running, remove the stale file:
              rm /opt/homebrew/var/postgresql@19/postmaster.pid

            To start postgresql@19 now and restart at login:
              brew services start postgresql@19
            Or, if you don't want/need a background service you can just run:
              LC_ALL="en_US.UTF-8" /opt/homebrew/opt/postgresql@19/bin/postgres -D /opt/homebrew/var/postgresql@19

        Install pgadmin4
            brew install --cask pgadmin4

    ```

 7. Create a account in render.com
        Create a postgres free data base - available for 30 days
            Database name -Trip
        Postgres version by default is 18
        
        username - sumant
        password is revealed on UI
        Get the external database URL- revealed in UI

8. add connection in pgadmin
    name- TripAgent
    hostname - host name is present in external url after @ to .com
    maintenance database name - after  / in external url
    username and password is present in the url
    save password and save the information

    
9. add DEFAULT_ORIGIN_IATA in .env file to set the travel origin

10. get groq api key 
    search in google 
    visit it , add email and an email will be sent to your email id
    Create API key
    copy the api key in .env file

11. Get avaiationstack API Key
    Create a account
      open dashboard   
      copy the API key in .env

12. langsmith api key for tracing
     open smith.langchain.com
     Create an account
     Fter account is created. Down left side there is an button/link settings
        After clicking that you will find apiu key on a dialog box
        Give a name and select a duration
        Copy the key and paste in .env file

14. Give a name to langsmith project,
    it will create a project in langsmiuth UI

15. Distribute the project into Folders
16. Create a folder called tools
17. Add a constructor in tools
    __init__.py
18. add files in tools
    travily_tool.py
    flight_tool.py
19. add in project folder i.e. main folder
        app.py
        backend.py
20. Add template folder because fast api needs template folder and index.html file
        Add index.html

        css and javascript file will be added in static folder
    
21. create tavily tool with tavily client, import os, get env, tavily client from tavily
        create search tavily function with query
        filter the response 
        trim the content to 300 characters to reduce the token cost of llm
        create test.py and add a query and test it.

22. create flight tool with aviation stack
        Api is 
         ```https://api.aviationstack.com/v1/flight```
         Add 
            ```
                os.environ["SSL_CERT_FILE"] = certifi.where()
                os.environ["REQUEST_CS_BUNDLE"] = certifi.where()
            ```
        
        Copied the flight tool from instructor repo
            ``
            https://github.com/entbappy/TripMate-AI-A-Multi-Agent-Travel-Planner-with-LangGraph/blob/main/tools/flight_tool.py
            ``

23. Update backend.py
    add a function to get database url - add sslmode=require for security on network

24. Get thr GROQ_API_KEY from env
    Define groq model access 
        using model `openai/gpt-oss-120b`

25. Define state

        class TravelState(TypedDict):
            messages: Annotated[list[AnyMessage], operator.add]
            user_query: str
            flight_results: str
            hotel_results: str
            itinerary: str
            llm_calls: int

26. Define Flight Agent - Fast Agent

    Not using custom function
    Directly using agent

27. Hotel agent
    use Tavily search and get the hotel information

28. Itenary Agent
    used llm to generate the itenary

    Added message = [response]

29. Final Response Agent
    Added message = [response]

30. Completed all 4 agents

31. Build Graph

32. edge connection

33. add database connection to postgres setup

34. compile the graph with checkpointer

35. Function for Fast API

36. Create run travel agent function
    Run Travel Agent function





# Multi-Agent-System-using-LangGraph-MCP-Supervisor-Guardrails-HITL

A demo multi-agent system that uses LangGraph and MCP to implement a travel-planning assistant with a Supervisor, input Guardrails, and Human-In-The-Loop (HITL) approval flows. The project includes a FastAPI frontend, example MCP server, and client helpers to demonstrate how agents, supervisors, and guardrails can be composed into a safe, reviewable planning pipeline.

Key ideas:
- Multi-agent coordination using LangGraph and MCP
- Supervisor agent to manage complex workflows
- Input guardrails to validate user requests
- Human-in-the-loop approval for generated plans

Contents
- `app.py`: FastAPI web frontend and API endpoints
- `backend.py`: core agent orchestration / travel-planner logic
- `mcp_client.py`: client helpers to interact with the MCP server
- `custom_weather_mcp_server.py`: example MCP server for weather checks
- `templates/`, `static/`: frontend UI assets (HTML, JS, CSS)

Features
- Interactive web UI for sending travel planning prompts
- Endpoint for drafting travel plans and separate approval endpoint
- Example MCP server demonstrating domain adapters (weather, checkpoints)

Prerequisites
- Python 3.10+ (recommended)
- Git (to clone the repo)
- A virtual environment tool (venv) or similar

Quick start (Windows)

1. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1    # PowerShell
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Run the FastAPI app (development)

```powershell
# option A (run module)
python app.py

# option B (uvicorn)
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

4. Open the web UI

Visit http://127.0.0.1:8000 in your browser to use the TripMate frontend.

Running the MCP server (example)
- The repository includes `custom_weather_mcp_server.py` as an example MCP server. Run it in a separate terminal if you want to experiment with custom adapters used by the demo.

```powershell
# start example MCP server (if needed)
python custom_weather_mcp_server.py
```

API Endpoints
- `POST /api/travel` — create or resume a travel planning thread. JSON: `{ "message": "<user prompt>", "thread_id": "optional-thread-id" }`
- `POST /api/travel/approve` — approve or request revisions for a draft. JSON: `{ "thread_id": "<id>", "approved": true|false, "feedback": "optional" }`
- `GET /health` — basic health check and features list

Configuration & environment
- Secrets and API keys are not included in the repo. Use environment variables or a `.env` file for any required keys consumed by `langgraph`, `langchain`, or other adapters.

Development notes
- The project keeps synchronous convenience wrappers in `backend.py` while running an async FastAPI server — `nest_asyncio` is applied in `app.py` to allow the sync helpers to call async MCP helpers.
- Tests are not included; to experiment, interact with the web UI or call the API endpoints directly.

Contributing
- Contributions are welcome. Please open issues or pull requests for bug fixes, documentation improvements, or new adapter examples.

License
- This repository follows the license in the `LICENSE` file.

Acknowledgements
- Built as a demonstration of LangGraph + MCP patterns with supervisor and guardrail concepts.

Contact
- For questions or suggestions, open an issue or contact the repository owner.


MCP
1. Create test mcp file
2. Add requirements
    langchain-mcp-adapters==0.3.0 -- for creating mcp clients
    nest_asyncio==1.6.0 -- asynchronous programming- Allows to handle nested event loops
    mcp==1.28.1 -- to create the custom mcp server
3. Create a test mcp client 
    add tavily remote mcp server in MultiServerMCPClient
        ```
            {
                "tavily" :{
                    "transport": "http",
                    "url" :  "https://mcp.tavily.com/mcp/",
                    "headers" : {"Authorization": f"Bearer {TAVILY_API_KEY}"}
            }}
    
        ```
4. Add function to fetch all available tools provided by tavily and print the response
5. In test.py run the function
    ``` Available tools:

        tavily_search
        tavily_extract
        tavily_crawl
        tavily_map
        tavily_research
    ```
6. Create tavily search query function
7. Add it to test and execute with query
    print the result

8. Use MCP server in tavily search
    import few dependencies
    updated the llm model because token usage exceeded the free limit
        using `openai/gpt-oss-20b`
    ```
        from mcp_client_test import tavily_mcp_search
        import asyncio
        # This is to allow nested event loops for async call in FastAPI
        import nest_asyncio
        nest_asyncio.apply()
    ```
    Instead of using agent update
    ``` 
        hotel_results = asyncio.run(tavily_mcp_search(query))
    ```
9. run app.py

