# {{PROBLEM}} Class Design Recipe


## 1. Describe the Problem

As a user
So that I can keep track of my music listening
I want to add tracks I've listened to and see a list of them.

Assumptions:
user inputs strings

## 2. Design the Class Interface

_Include the initializer, public properties, and public methods with all parameters, return values, and side-effects._

```python
# EXAMPLE

class TrackList:
    # User-facing properties:
    #   tracks: list[str]

    def __init__(self):
        # Parameters: None
        # Side effects:
        #   Sets a empty track list
        pass # No code here yet

    def add_track(self, track):
        #Parameters:
        #Track: string
        #Returns:
        #True or False based on whether successfully added
        pass

    def list_tracks(self):
        #Parameters:
        #None
        #Returns:
        #List of tracks
        pass

```

## 3. Create Examples as Tests

_Make a list of examples of how the class will behave in different situations._

``` python
# EXAMPLE

'''
Creating a new tracklist initialises with an empty list
'''
tracklist = TrackList()
tracklist.tracks == []

'''
Adding one track appends tracklist by one
'''

tracklist = TrackList()
tracklist.add_track("Test") => True
tracklist.tracks == ["Test"]

'''
Duplicate tracks arent added 
'''
tracklist = TrackList()
tracklist.add_track("Test") => True
tracklist.add_track("Test") => False
tracklist.tracks == ["Test"]

'''
Adding one track and then using list_tracks should give  the track

'''
tracklist = TrackList()
tracklist.add_track("Test") => True
tracklist.list_tracks() => ["Test"]

'''
Adding multiple tracks and then using list_tracks should list the tracks

'''
tracklist = TrackList()
tracklist.add_track("Test") => True
tracklist.add_track("Another") => True
tracklist.list_tracks() => ["Test", "Another"]

```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._
