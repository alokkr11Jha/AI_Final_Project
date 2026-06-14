
SUPPORTED_LANGUAGE=["en"]

INVALID_PATTERNS=["\x00",
                  "\b",
                  "\r"]


BLOCKED_PATTERNS = [
        "api_key",
        "password",
        "secret",
        "token",
        "private key"
    ]

TOXIC_TERMS = [
        "hate",
        "kill",
        "terrorist"
    ]

ACTION_VERBS=[
"analyze",
"compare",
"summarize",
"generate",
"retrieve",
"search",
"create",
"evaluate",
"monitor",
"publish",
"notify"
]

DEPENDENT_WORDS=[
"then",
"after",
"before",
"based-on",
"followed-by",
"using-the-result"
]