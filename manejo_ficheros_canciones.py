liked_songs = {
    "Bad Habits": "Ed Sheeran",
    "I'm Just Ken": "Ryan Gosling",
    "Mastermind": "Taylor Swift",
    "Uptown Funk": "Mark Ronson ft. Bruno Mars",
    "Ghost": "Justin Bieber"
}
def write_liked_songs_to_file(liked_songs, song_file):
  with open(song_file, 'a') as songs: #a is an append mode, if you want to write to the file without overwriting the previous content. Instead, put 'w'
    for title, artist in liked_songs.items():
      songs.write(f'{title}: {artist}\n')

write_liked_songs_to_file(liked_songs, 'liked_songs.txt')
write_liked_songs_to_file({"Título": "Artista"}, 'liked_songs.txt') #we can write more songs to the same file without overwriting the previous ones