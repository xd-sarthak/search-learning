from lib.util import load_movies

def search_command(query,n_results):
    data = load_movies()
    res = []
    for movie in data:
        if query in movie['title']:
            res.append(movie)
        if len(res) >= n_results:
            break
    return res