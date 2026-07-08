from agents import build_search_agent,reader_search_agent,writer_chain,critic_chain

def run_research_pipeline(topic : str) -> dict :
    state= {}
    print("\n"+" ="*50)
    print("Step 1- search agent is working...")
    print("="*50)

    search_agent=build_search_agent()
    final_stage=search_agent.invoke( {
        "messages":[("user", f"Find recent and reliable information on the topic: {topic}.")],
    })
    state["search_results"]=final_stage["messages"][-1].content
    print("\n search results", state["search_results"])

    # reader agent
    print("\n"+" ="*50)
    print("Step 2- reader agent is working...")
    print("="*50)
    reader_agent= reader_search_agent()
    reader_output=reader_agent.invoke(
        {
            "messages": [
                ("user",    
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_results'][:800]}")
            ]
        }
    )
    state["scraped_content"]=reader_output["messages"][-1].content
    print("\n scraped content:\n",state["scraped_content"])

    #step 3- writer chain
    print("\n"+ "="*50)
    print("Step 3: writer chain is working...")
    print("="*50)

    research_combined=(
        f"SEARCH_RESULTS: \n{state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )
    state["report"]=writer_chain.invoke(
        {
            "topic": topic,
            "research": research_combined
        }
    )
    print("\n final report\n",state["report"])

    #step 4- critic chain
    print("\n"+" ="*50)
    print("Step 4- critic chain is working...")
    print("="*50)

    state["feedback"]=critic_chain.invoke(
        {
            "report": state["report"]
        }
    )
    print("\n critic report", state["feedback"])
    return state

if __name__=="__main__":
    topic=input("Enter a research topic: ")
    run_research_pipeline(topic)