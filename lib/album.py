from lib.main_model import *

class Album(MainModel):
    # We initialise with all of our attributes
    # Each column in the table should have an attribute here
    def __init__(self, id, name, artist_id):
        self.id = id
        self.name = name
        self.artist_id = artist_id

    # This method allows our tests to assert that the objects it expects
    # are the objects we made based on the database records.

    # This method makes it look nicer when we print an Artist
    def __repr__(self):
        return f"Artist({self.id}, {self.name}, {self.genre})"
