from langgraph.graph import StateGraph, END
from langgraph.checkpoint.sqlite import SqliteSaver
from typing import Dict, List
import sqlite3
import uuid

from controllers.agentsetup import build_graph



class AgentManager:
    def __init__(self):
        self.threads: Dict[str, dict] = {}
        self.graph = build_graph()                 # LangGraph instance
        #self.partial_message = ""
        self.response = {}
        self.max_iterations = 10                   # Max iterations for running agent loop
        #self.iterations = []
        self.iterations: Dict[str, int] = {}        # Thread store (thread_id -> thread dict)
        self.responses: Dict[str, dict] = {}        # Store last response per thread
        self.partial_messages: Dict[str, str] = {}  # Output message accumulator per thread
        #self.threads = []
        #self.thread_id = -1
        #self.thread = {"configurable": {"thread_id": str(self.thread_id)}}
        

    def create_thread(self):
        thread_id = str(uuid.uuid4())
        self.threads[thread_id] = {"configurable": {"thread_id": thread_id}}
        self.iterations[thread_id] = 0
        self.partial_messages[thread_id] = ""
        self.responses[thread_id] = {}
        return thread_id

    def run_agent(self, thread_id: str, topic: str, stop_after: List[str]):
        if thread_id not in self.threads:
            raise ValueError("Invalid thread ID")
        
        config = {
            'task': topic,
            'max_revisions': 2,
            'revision_number': 0,
            'lnode': "",
            'planner': "no plan",
            'draft': "no draft",
            'critique': "no critique",
            'content': ["no content"],
            'queries': "no queries",
            'count': 0
        }
        
        thread = self.threads[thread_id]
        #response_log = []
        
        while self.iterations[thread_id] < self.max_iterations:
            #result = self.graph.invoke(config, thread)
            self.response = self.graph.invoke(config, thread)
            self.iterations[thread_id] += 1
            print(self.response)
            self.partial_messages[thread_id] += str(self.response)
            self.partial_messages[thread_id] += f"\n------------------\n\n"
            #response_log.append(dict(result))
            lnode,nnode,_,rev,acount = self.get_disp_state(thread_id)
            yield self.partial_messages,lnode,nnode,thread_id,rev,acount
            config = None #need to reset config
            if not nnode:  
                return
            if lnode in stop_after:
                return
            else:
                pass
            #config = None
        return
    
    def get_disp_state(self,thread_id):
        current_state = self.graph.get_state(self.threads[thread_id])
        lnode = current_state.values["lnode"]
        acount = current_state.values["count"]
        rev = current_state.values["revision_number"]
        nnode = current_state.next
        #print  (lnode,nnode,self.thread_id,rev,acount)
        return lnode,nnode,thread_id,rev,acount