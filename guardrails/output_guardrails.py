import re
from config.settings import Settings
from common.common_constants import BLOCKED_PATTERNS,TOXIC_TERMS


class OutputGuardrails:

    def validate(self,response: str):
        self.validate_empty_response(response)
        self.validate_response_length(response)
        self.validate_sensitive_data(response)        
        self.validate_toxic_content(response)

    def validate_empty_response(self,response: str):
        if response is None:
            raise ValueError("Response cannot be null")

        if not response.strip():
            raise ValueError("Response cannot be empty")

    def validate_response_length(
        self,
        response: str):
        if (len(response) > int(Settings.MAX_RESPONSE_LENGTH)):
            raise ValueError("Response too large")

    def validate_sensitive_data(self, response: str):

        response_lower = response.lower()
        for pattern in BLOCKED_PATTERNS:

            if pattern in response_lower:

                raise ValueError("Sensitive data detected")

    def validate_toxic_content(self,response: str):

        response_lower = response.lower()
        for word in TOXIC_TERMS:

            if word in response_lower:
                raise ValueError("Toxic content detected")