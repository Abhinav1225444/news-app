import requests
import tkinter as tk

def getNews():
    api_key = "69098ca7575f42069325e5168a565e07"
    url = "https://newsapi.org/v2/top-headlines?country=us&apiKey=" + api_key
    news = requests.get(url).json()
    articles = news.get("articles", [])

    my_news = ""
    for i in range(min(10, len(articles))):  # to avoid IndexError if less than 10 articles
        title = articles[i].get("title", "No Title")
        my_news += f"{i + 1}. {title}\n\n"

    label.config(text=my_news)


canvas = tk.Tk()
canvas.geometry("900x600")
canvas.title("News App")

button = tk.Button(canvas, font=("Helvetica", 14), text="Reload", command=getNews)
button.pack(pady=20)

label = tk.Label(canvas, font=("Helvetica", 12), justify="left", wraplength=800, anchor="w")
label.pack(pady=20)

getNews()
canvas.mainloop()
