"""Hand-picked Lewis and Clark quotations: place | first words | last words. The text between is copied from the journals."""
PICKS = '''Great Falls|the remaining part of about 200 yards on my right|grandest sight I ever beheld
White Cliffs|As we passed on it seemed as if those seens|never have and end
Gates of the Rocky Mountains|from the singular appearance of this place|gates of the rocky mountains
Floyd's Bluff|Floyd Died with a great deel|write me a letter
Fort Mandan|entertaing as I do|happy of my life
Dividing ridge|exultingly stood with a foot|endless Missouri
Beaver's Head|this hill she says her nation calls|head of that animal
Three Forks|The Indian woman recognizes the country|no great distance
Jefferson's River|we called the S. W. fork|Thomas Jefferson
Bad River|I Drew my Sword|under arms
Shoshones|bothe parties now advanced|national hug
Quawmash flats|the quawmash is now in blume|Sworn it was water
Camp Disappointment|we set out biding a lasting adieu|camp disappointment
Salt works|we found it excellent, fine|20th ult
St. Louis|we were met by all the village|inhabitants
St. Charles|proceeded on under a jentle|Missourie'''.splitlines()
def pick(ch):
    out = {}
    for l in PICKS:
        n, a, z = l.split('|')
        for k, (_, ps) in enumerate(ch):
            t = ' '.join(ps); i = t.find(a); j = t.find(z, i)
            if i >= 0 and 0 < j - i < 420:
                q = t[i:j + len(z)]; out[n] = (k, ('' if q[0].isupper() else '… ') + q + ' …'); break
        else: print('  pick not found:', n)
    return out
