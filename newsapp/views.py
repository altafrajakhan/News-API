from django.shortcuts import render
import requests

API_KEY = "58c6a8f7d3634b5a9ac7eac840731901"

def home(request):
    query = request.GET.get("q", "technology")

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": query,
        "apiKey": API_KEY,
    }

    articles = []
    carousel = []
    error = None

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if data.get("status") == "error":
            error = data.get("message", "Something went wrong fetching news.")
        else:
            articles = data.get("articles", [])
            carousel = articles[:3]   # First 3 news articles for the carousel

    except requests.exceptions.RequestException:
        error = "Could not connect to the news service. Please try again later."

    context = {
        "articles": articles,
        "carousel": carousel,
        "error": error,
        "query": query,
    }

    return render(request, "index.html", context)