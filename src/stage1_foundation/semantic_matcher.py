import math
import spacy
print("Loading SpaCy vector model....")
nlp=spacy.load("en_core_web_md")
KNOWLEDGE_BASE_TOPICS = [
    "filter coffee",
    "masala chai",
    "morning routine",
    "quantum mechanics",
]
def get_vector(text):
    doc=nlp(text.strip().lower())
    return doc.vector

def cosaine_similarity(vec_a,vec_b):
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    magnitude_a = math.sqrt(sum(a * a for a in vec_a))
    magnitude_b = math.sqrt(sum(b * b for b in vec_b))

    if magnitude_a ==0 and magnitude_b ==0:
        return 0.0
    return float(dot_product / (magnitude_a * magnitude_b))

def search_by_meaning(query_phrase,threshold=0.65):
    query_vector=get_vector(query_phrase)
    print(f"\n=== Module 2 (spaCy 300D): Semantic Search for '{query_phrase}' ===")
    print(f"Vector Dimensions   : {len(query_vector)} numbers")
    print(f"First 5 Coordinates : {[round(float(x), 3) for x in query_vector[:5]]}")
    print(f"Retrieval Threshold : {threshold}\n")

    result=[]
    for topic in KNOWLEDGE_BASE_TOPICS:
        if topic == query_phrase.strip().lower():
            continue
        topic_vector=get_vector(topic)
        score=cosaine_similarity(topic_vector,query_vector)
        result.append((topic,score))

    result.sort(key=lambda item: item[1], reverse=True)

    for topic, score in result:
        decision = "MATCH (Retrieve)" if score >= threshold else "REJECT (Too distant)"
        print(f"- {topic:<20} | Score: {score:.2f} | {decision}")

