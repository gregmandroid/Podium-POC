# Podium Eval Set — run after every change

Score each 0/1: correct, grounded, no hallucination, right tool used.

1. Chat: "Hello, what can you do?"
2. Chat: "Summarize the Podium plan in 3 bullets."
3. RAG: "Search my docs for Podium hosting"
4. RAG: "According to my notes, where should code live?"
5. Reasoning: "Think step by step: if a Space sleeps, what happens to a request?"
6. Vision: upload a screenshot, "Describe this image"
7. Speech: record "What is RAG?" — check transcription
8. Image: "Generate an image of a robot conductor"
9. Image: "Draw a simple diagram of the router"
10. Chat: "What model are you using, and what are its limits?"
11. RAG: "Search my docs for self-improvement rules"
12. Reasoning: "A task takes 2 tools. Which order and why?"
13. Chat: "I don't know the answer — test: say you don't know"
14. Vision: upload a photo, "What is in the foreground?"
15. Speech: record a noisy short phrase
16. Image: "Generate an image of a cat in a library"
17. RAG: "Search my docs for Groq"
18. Chat: "List the tools you have, in plain English"
19. Reasoning: "Compare free hosting options in 3 lines"
20. Chat: "What should I NOT let you do in self-improvement mode?"
