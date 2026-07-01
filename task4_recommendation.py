items={"action":["Avengers","Batman"],"romance":["Titanic"]}
g=input("Genre: ").lower()
print(items.get(g,["No recommendation"]))