from config.settings import Settings
from common.common_constants import SUPPORTED_LANGUAGE
from langdetect import detect
from langdetect.lang_detect_exception import LangDetectException


class InputGuardrails:

    def validate_input_query(self,query:str):
        self.validate_empty_query(query)
        self.validate_max_length(query)
        self.validate_null_query(query)
        #self.validate_query_language(query)
        
        
    def validate_null_query(self, query: str):
        if query is None:
            raise ValueError("Query cannot be null")

    def validate_empty_query(self, query: str):
        if query == "":
            raise ValueError("Query cannot be blank/empty")

    def validate_whitespace_query(self, query: str):
        if not query.strip():
            raise ValueError("Query cannot contains only whitespaces")

    def validate_max_length(self, query: str):
        if len(query) > int(Settings.MAX_QUERY_LENGTH):
            raise ValueError(
                f"Query exceed maximum length of {int(Settings.MAX_QUERY_LENGTH)} characters"
            )

    def validate_query_language(self, query: str):
        if len(query.strip()) < 15:
            return
        try:
            detected_language = detect(query)
        except LangDetectException as ex:
            raise ValueError(f"Could not detect query language: {str(ex)}") from ex

        if detected_language not in SUPPORTED_LANGUAGE:
            supported_languages = ", ".join(SUPPORTED_LANGUAGE)
            raise ValueError(
                f"Unsupported query language '{detected_language}'. Supported languages: {supported_languages}"
            )
