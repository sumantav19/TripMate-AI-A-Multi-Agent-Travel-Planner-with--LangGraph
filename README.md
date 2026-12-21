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

