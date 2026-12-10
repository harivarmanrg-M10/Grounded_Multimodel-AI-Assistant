from src.stage1_foundation.tokenizer_guardrail import check_text
from src.stage1_foundation.semantic_matcher import search_by_meaning
user_message=input("\nEnter the message you want to send: ")
check_text(user_message)
search_by_meaning(user_message,threshold=0.65)
