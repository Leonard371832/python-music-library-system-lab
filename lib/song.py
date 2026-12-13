
class Song:
    # Class attributes
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}

    artists_count = artist_count

    # Instance Method definition
    def __init__(self, name, artist, genre):

        # Instance attributes for individual song
        self.name = name
        self.artist = artist
        self.genre = genre 

        # Update the shared class attributes whenever a song is created 
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod         # class method decorator
    def add_song_to_count(cls):

        # Increase the total number of songs by one
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # Add the genre only if it is not already in the list

        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Add the artist only if it is not already in the list
        
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        # If the genre exists, increase its count
        # Otherwise, create it with an initial count of one
        if genre in cls.genre_count: 
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artists_count(cls, artist):
        # If the artist exists, increase their song count 
        # Otherwise, create the artist with an initial count of one
        
        if artist in cls.artist_count:
            cls.artist_count[artist] += 1
        else:
            cls.artist_count[artist] = 1
            




    
