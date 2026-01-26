class TrackList:
    # User-facing properties:
    #   tracks: list[str]

    def __init__(self):
        # Parameters: None
        # Side effects:
        #   Sets a empty track list
        self.tracks = []

    def add_track(self, track):
        #Parameters:
        #Track: string
        #Returns:
        #True or False based on whether successfully added

        if track != "" and track not in self.tracks:
            self.tracks.append(track)
            return True

        return False

    def list_tracks(self):
        #Parameters:
        #None
        #Returns:
        #List of tracks
        return self.tracks