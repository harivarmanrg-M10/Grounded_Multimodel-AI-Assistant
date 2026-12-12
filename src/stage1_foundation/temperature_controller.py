import json
import math
import ollama
from spacy.kb import get_candidates

model_name="qwen3.5:4b"
def candidates_and_scores(prompt):
    instruction=("Given a football prompt, suggest 4 short next-step words or phrases (1-2 words each) "
        "and give each a score from -3.0 to +4.0 based on how likely it comes next. "
        'Return ONLY a JSON object like {"box": 3.2, "corner": 1.0}.')
    response=ollama.chat(
        model=model_name,
        messages=[{"role":"system","content":instruction},
                  {"role":"user","content":prompt}],
        format="json",
        options={"temperature":0.0}
    )
    content=response["message"]["content"]
    data=json.loads(content)

    scores={}
    for word,score in data.items():
        scores[str(word).strip()]=float(score)
    return scores


def apply_temperature(scores, temperature):
    if temperature<=0:
        best_word=max(scores,key=scores.get)
        result={}
        for word in scores:
            if word==best_word:
                result[word]=1.0
            else:
                result[word]=0.0
        return result

    scaled={}
    for word, score in scores.items():
        scaled[word]=score/temperature

    highest=max(scaled.values())
    exp_values={}
    total=0.0
    for word, val in scaled.items():
        exp_val = math.exp(val - highest)
        exp_values[word] = exp_val
        total = total + exp_val

    probabilities = {}
    for word, exp_val in exp_values.items():
        probabilities[word] = exp_val / total
    return probabilities


def pick_temperature(prompt):
    text=prompt.lower()
    Creative_words=["chant", "slogan", "story", "headline", "brainstorm", "creative", "idea"]
    for word in Creative_words:
        if word in text:
            return 0.8,"creative"
    return 0.0,"factual"

def run_football_temperature_demo(prompt):
    temp ,mode=pick_temperature(prompt)
    print(f"\nPrompt : {prompt}")
    print(f"Mode   : {mode} (Temperature = {temp})")
    print(f"Model  : {model_name}\n")

    scores=candidates_and_scores(prompt)
    print("Ollama candidates and score: ",scores)

    for t in [0.0,0.5,1.0,1.5]:
        probs = apply_temperature(scores, t)
        parts = []
        for word, p in probs.items():
            parts.append(f"{word}: {p * 100:.1f}%")
        print(f"T = {t:<3} -> " + ", ".join(parts))

    reply=ollama.chat(
        messages=[{"role":"user","content":prompt}],
        options={"temperature":temp},


    )
    print("\nModel Reply:")
    print(reply["message"]["content"])




