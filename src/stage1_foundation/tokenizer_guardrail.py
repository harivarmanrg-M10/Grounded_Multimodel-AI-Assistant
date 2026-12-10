import tiktoken
tokenizer=tiktoken.get_encoding("o200k_base")
def check_text(user_text):
    token_ids=tokenizer.encode(user_text)
    print("\nOriginal text:", user_text)
    print("Total tokens :", len(token_ids))
    print("Token IDs    :", token_ids)
    print("\n--- How the AI slices your text ---")

    for token_id in token_ids:
        piece=tokenizer.decode([token_id])
        print(f"ID {token_id}  --->  '{piece}'")

    print("\n--- Guardrail Check ---")
    trap_found = False

    words=user_text.replace("#","").replace(":","")
    for word in words:
        if word.isdigit() and len(word)>=4:
            print(f"[ALERT] Long number '{word}' found! Send to a calculator tool.")
            trap_found=True
    lower_text = user_text.lower()
    if "how many" in lower_text and ("letter" in lower_text or "'r'" in lower_text or "'e'" in lower_text):
        print("[ALERT] Letter-counting question found! Use Python code instead of AI.")
        trap_found = True
    if not trap_found:
        print("[OK] No traps found. Safe to send to the AI!")






