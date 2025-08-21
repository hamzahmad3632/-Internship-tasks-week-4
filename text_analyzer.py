# text_analyzer.py
import gradio as gr
import re

def analyze_text(text):
    if not text:
        text = ""
    total_chars = len(text)
    chars_no_spaces = len(text.replace(" ", ""))
    words_list = re.findall(r"\b\w+\b", text)
    words = len(words_list)
    sentences = len(re.findall(r'[.!?]+', text))
    avg_word_len = (sum(len(w) for w in words_list) / words) if words else 0.0

    result = (
        f"Total characters: {total_chars}\n"
        f"Characters (no spaces): {chars_no_spaces}\n"
        f"Words: {words}\n"
        f"Sentences: {sentences}\n"
        f"Average word length: {avg_word_len:.2f}"
    )
    return result

demo = gr.Interface(
    fn=analyze_text,
    inputs=gr.Textbox(lines=8, placeholder="Type or paste text here..."),
    outputs="text",
    title="Text Analyzer — Character & Word Count",
    description="Counts characters, words, sentences, and average word length."
)

if __name__ == "__main__":
    demo.launch()  # opens a local web UI (http://127.0.0.1:7860)
