from guardrails.input_guardrails import InputGuardrails
from guardrails.output_guardrails import OutputGuardrails

class GuardrailsService:
    
    def __init__(self):
        self.input_guardrails=InputGuardrails()
        self.output_guardrails=OutputGuardrails()
    
    def validate_input_query(self,query:str):
        self.input_guardrails.validate_input_query(query)
    
    def validate_response(self,response:str):
        self.output_guardrails.validate(response)