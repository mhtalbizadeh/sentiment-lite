import json

with open("dic/negative_feeling_dic.json", "r", encoding="utf-8") as f:
    negative = json.load(f)
with open("dic/positive_feeling_dic.json", "r", encoding="utf-8") as f:
    positive = json.load(f)
with open("dic/neutral_feeling_dic.json", "r", encoding="utf-8") as f:
    neutral = json.load(f)

positive_words = positive["positive"]
negative_words = negative["negative"]
neutral_words  = neutral["neutral"]

def exitFeel(userText: str) -> str:
    words = userText.lower().split()

    pos_hits = sum(w in positive_words for w in words)
    neg_hits = sum(w in negative_words for w in words)
    neu_hits = sum(w in neutral_words for w in words)

    if pos_hits > max(neg_hits, neu_hits):
        return "User is good feeling 😊"
    elif neg_hits > max(pos_hits, neu_hits):
        return "User is bad feeling 😞"
    else:
        return "User is neutral feeling 😐"

userText = input("Enter your sentence: ")
result = exitFeel(userText)
print(result)
