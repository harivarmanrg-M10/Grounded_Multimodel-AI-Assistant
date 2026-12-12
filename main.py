from src.stage1_foundation.tokenizer_guardrail import check_text
from src.stage1_foundation.semantic_matcher import search_by_meaning
from src.stage1_foundation.temperature_controller import run_football_temperature_demo
user_message=input("\nEnter the message you want to send: ")
sample_prompt = "During a stoppage-time counterattack, the winger whipped a low cross into the "
check_text(user_message)
search_by_meaning(user_message,threshold=0.65)
run_football_temperature_demo(sample_prompt)
