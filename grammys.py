from functools import reduce

# List of songs with their durations (in minutes)
playlist = [('What Was I Made For?', 3.42), ('Just Like That', 5.05), ('Song 3', 6.55), ('Leave The Door Open', 4.02), ('I Can\'t Breath', 4.47), ('Bad Guy', 3.14)]

def longer_than_five_minutes(song):
    duration = song[1]
    if duration > 5:
        return song
    else:
        return False

# this way we dont keep the result more_than_five_minutes = filter(longer_than_five_minutes, playlist)
more_than_five_minutes = list(filter(longer_than_five_minutes, playlist))#this way we do, we generate a list
print(list(more_than_five_minutes))


def minutes_to_seconds(minutes):
    seconds = minutes[1]*60
    return seconds

seconds_converted = map(minutes_to_seconds, playlist)
print(list(seconds_converted))
seconds_converted = list(map(minutes_to_seconds, playlist)) #same as filter()
def add_durations(total_time, time):
    return total_time + time
total_time_playlist = reduce(add_durations, seconds_converted)
print(total_time_playlist)
def names(name):
    title = name[0]
    return title
only_names = list(map(names, more_than_five_minutes))
print(only_names)