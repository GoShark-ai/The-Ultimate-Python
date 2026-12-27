def called():
    global var  # but now you can acess them globally
    var = "Python" # default it is locall variable & you can't acess globally it


called()

print(var) # Checkout it work's