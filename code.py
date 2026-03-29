#libraries: pip install transformers, pip install torch, UI development using Gradio

from transformers import pipeline
import random

sentiment_pipeline=pipeline("sentiment-analysis")

emoji_dict = {
    "POSITIVE": ["😄", "😁", "😊", "🥰", "🤩", "😍", "❤️", "👍"],
    "NEGATIVE": ["😢", "😭", "😠", "😡", "💔", "👎"],
    "NEUTRAL":  ["😐", "😶", "🤔", "😑"]
}


keyword_emoji = {
    "happy": ["😊", "😁", "🥳"],
    "love": ["❤️", "😍", "💕"],
    "angry": ["😡", "😠", "🤬"],
    "sad": ["😢", "😭", "💔"],
    "fun": ["😆", "🎉", "🥳"],
    "excited": ["🤩", "🎉", "😃"]
}

def generate_emojis(text):
  result=sentiment_pipeline(text)[0]
  label=result["label"]
  sentiment_emojis=random.sample(emoji_dict.get(label, ["🙂"]), 3)
  keyword_emojis=[]
  for keyword in keyword_emoji:
    if keyword in text.lower():
      keyword_emojis.extend(keyword_emoji[keyword])
  all_emojis=list(set(sentiment_emojis+keyword_emojis))
  return ''.join(all_emojis)

input_text=input("Enter your mood or sentence: ")
emojis=generate_emojis(input_text)
print(f"Your Emoji Mood: {emojis}")

#pip install gradio

import gradio as gr

def emoji_ui(text):
  return generate_emojis(text)

gr.Interface(fn=emoji_ui, inputs="text", outputs="text", title="EmojiMoodChanger").launch()
