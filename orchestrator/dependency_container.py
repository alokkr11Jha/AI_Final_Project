from graph.graph_builder import GraphBuilder
from langchain_groq import ChatGroq
from agents.router_agent import RouterAgent
from agents.reasoning_agent import ReasoningAgent
from agents.retrieval_agent import RetrievalAgent
from agents.tools_agent import ToolsAgent
from graph.nodes.reasoning_node import ReasoningNode
from graph.nodes.retrieval_node import RetrievalNode
from graph.nodes.router_node import RouterNode
from graph.nodes.tool_node import ToolNode
from services.rag.embedder import Embedder
from services.rag.retriever import Retriever
from services.rag.vectorstore import VectorStore
from services.rag.chunking_service import ChunkingService
from services.rag.ingestion_service import IngestionService
from services.rag.rag_service import RAGService
from guardrails.guardrails_service import GuardrailsService
from memory.memory_retriever import MemoryRetriever
from memory.memory_store import MemoryStore
from memory.memory_evaluator import MemoryEvaluator
from memory.memory_extractor import MemoryExtractor
from memory.short_term_memory.short_term_conversation_impl import ShortTermConversationImpl
from config.settings import Settings
from langchain_community.embeddings import HuggingFaceEmbeddings
from services.fallback.falback_mechanism import FallbackMechanism
from services.resilience.circuit_breaker import CircuitBreaker
from services.resilience.retry_service import RetryService


class DependencyContainer:
    def __init__(self):
        self.bootstrap()
    
    def bootstrap(self):
        self.initialize_llm()
        self.initialize_rag_service()
        self.initialize_agents()
        self.initialize_graph_node()
        self.initialize_graph_builder()
        self.initialize_guardrails_service()
        self.initialize_memory_components() 
        self.initialize_fallback_mechanism()

    def initialize_fallback_mechanism(self):
        self.fallback_mechanism=FallbackMechanism(self.reasoning_agent)

    def initialize_memory_components(self):
        self.memory_store=MemoryStore(llm=self.base_model,embedder=self.embedder)
        self.memory_retriever=MemoryRetriever(self.embedder,self.memory_store.vectorstore)
        self.memory_evaluator=MemoryEvaluator(self.base_model)
        self.memory_extractor=MemoryExtractor(self.base_model)
        self.short_term_conversation=ShortTermConversationImpl()

    def initialize_guardrails_service(self):
        self.guardrails_service=GuardrailsService()

    def initialize_graph_builder(self):
        self.graph_builder=GraphBuilder(tools_node=self.tool_node,router_node=self.router_node,retrieval_node=self.retrieval_node,reasoning_node=self.reasoning_node)

    def initialize_graph_node(self):
        self.router_node=RouterNode(self.router_agent)
        self.tool_node=ToolNode(self.tools_agent)
        self.reasoning_node=ReasoningNode(self.reasoning_agent,llm=self.base_model)
        self.retrieval_node=RetrievalNode(self.retrieval_agent)

    def initialize_rag_service(self):
        self.embedder=Embedder(self.embedding_llm)
        self.vectorstore = VectorStore(self.embedder.get_embedding_model())
        retriever:Retriever = Retriever(self.vectorstore)
        chunking_service:ChunkingService = ChunkingService()
        ingestion_service:IngestionService = IngestionService()

        self.rag_service = RAGService(
        retriever,self.vectorstore,chunking_service,ingestion_service)

    def initialize_agents(self):
        self.router_agent=RouterAgent(self.base_model)
        self.retry_service=RetryService()
        self.circuit_breaker=CircuitBreaker(self.retry_service)
        self.reasoning_agent=ReasoningAgent(self.main_llm,self.circuit_breaker)
        self.tools_agent=ToolsAgent(self.base_model)
        self.retrieval_agent= RetrievalAgent(self.base_model,self.rag_service)

    def initialize_llm(self):
        self.main_llm = ChatGroq(model=Settings.MAIN_MODEL)
        self.base_model= ChatGroq(model=Settings.BASE_MODEL)
        self.embedding_llm= HuggingFaceEmbeddings(model_name=Settings.EMBEDDING_MODEL)   