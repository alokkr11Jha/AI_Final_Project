from orchestrator.dependency_container import DependencyContainer
from common.base_module import BaseModule

class Orchestrator(BaseModule):
    
    def __init__(self,dependency_container:DependencyContainer):
        super().__init__()
        self.container=dependency_container
        
    async def execute(self, query:str,session_id):
        self.logger.info("Executing Orchestrator Service")
        self.container.guardrails_service.validate_input_query(query)
        short_term_memory_context= self.container.short_term_conversation.formatted_conversation(session_id)
        self.container.short_term_conversation.add_conversation(session_id=session_id,role='user',response=query)
        long_term_memory_context = self.container.memory_retriever.retrieve_memory(query)
        
        chunks=[]
        try:
            response_stream=self.container.graph_builder.execute(query,long_term_memory_context,short_term_memory_context)
            async for chunk in response_stream:
                    chunks.append(chunk)
                    yield chunk
        except Exception as ex:
                self.logger.info(f"Fallback activated as exception found: {ex}")
                fallback_stream = self.container.fallback_mechanism.execute_fallback(query=query,long_term_memory=long_term_memory_context,short_term_memory=short_term_memory_context)
                async for chunk in fallback_stream:
                    chunks.append(chunk)
                    yield chunk
                    
        full_response="".join(chunks)
        
        self.container.short_term_conversation.add_conversation(session_id=session_id,role='assistant',response=full_response)
        
        memory_store_required = self.container.memory_evaluator.should_store_in_memory(query=query,response=full_response)
        print(f"memory_store....{memory_store_required}")
        if memory_store_required:
            semantic_memory_response = self.container.memory_extractor.extract_memory(query=query,response=full_response)
            self.container.memory_store.store_memory(semantic_memory_response)


    async def execute_voice(
        self,
        query: str,
        session_id: str
    ):

        self.logger.info(
            "Executing Voice Orchestrator"
        )

        short_term_memory_context = (
            self.container
            .short_term_conversation
            .formatted_conversation(
                session_id
            )
        )

        self.container\
            .short_term_conversation\
            .add_conversation(
                session_id=session_id,
                role="user",
                response=query
            )

        chunks = []

        try:

            response_stream = (
                self.container
                .graph_builder
                .execute(
                    query,
                    "",
                    short_term_memory_context
                )
            )

            async for chunk in response_stream:

                chunks.append(
                    chunk
                )

                yield chunk

        except Exception as ex:

            self.logger.error(
                f"Voice Exception: {ex}"
            )

            yield (
                "Sorry, something "
                "went wrong."
            )

        full_response = "".join(
            chunks
        )

        self.container\
            .short_term_conversation\
            .add_conversation(
                session_id=session_id,
                role="assistant",
                response=full_response
            )