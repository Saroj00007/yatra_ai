langchain provide runnable interface with multiple methds. 

prompt templates. 
  --> simply a dynamic prompt. 


in langchain there is a pipline and everything works on the basis of that 

travel_chain = prompt (prompt temeplate) | travel_model | output_parser (extracting the text from ai message) 

actually lcel is a way of combining the runnable so that we can invoke at once and everything works smoothly. 

ok now what is agent
  agent = model + harness (modification around it)


here langchain create_agent automatically manages all the tool execution steps and all steps that we have to do manyally for tool calling 

state  | persistance | memory


create-agent automatically maintains the state through messages but persistency should be implemented by ourself through langgraph checkpointer. 


checkpointer : it is a snapshot that allow us to save the first agent messages so that we can continue from the same progress in the next invokation

and thread is simply the place where we store the id of the conversation so to help for continuation later. 

different checkpointer : 
   1. inmemorysaver 


Concept	Meaning
State	Data maintained during graph execution
Reducer	Determines how state updates are combined
Checkpoint	Snapshot of graph state
Checkpointer	Saves and retrieves checkpoints
Thread ID	Identifies a conversation thread
Short-term memory	Conversation continuity within a thread
Store	Persists application-defined information across threads
Long-term memory	Useful information retained across conversations


now comes the next important topic toolruntime , it simply contain the information of current agent execution


and one of the most important engineering rule, 
never put the business logic inside the tool. 


now comes the control layer while the agent execution : middleware. 













