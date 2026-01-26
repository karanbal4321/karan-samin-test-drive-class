from lib.tracklist import TrackList
import pytest
@pytest.fixture
def tracklist():
    tracklist = TrackList()
    return tracklist

class TestTrackList:
    def test_tracklist_initialises_with_empty_tracks_list(self, tracklist):
        assert tracklist.tracks == []
    
    def test_adding_empty_track_does_not_add(self, tracklist):
        assert tracklist.add_track("") == False
        assert tracklist.tracks == []
    
    def test_adding_one_track_appends_tracklist_by_one(self, tracklist):
        assert tracklist.add_track("Test") == True
        assert tracklist.tracks == ["Test"]
    
    def test_duplicate_tracks_arent_added(self, tracklist):
        assert tracklist.add_track("Test") == True
        assert tracklist.add_track("Test") == False
        assert tracklist.tracks == ["Test"]
    
    def test_list_tracks_returns_one_added_track(self, tracklist):
        assert tracklist.add_track("Test") == True
        assert tracklist.list_tracks() == ["Test"]
    

    def test_list_tracks_returns_multiple_added_tracks(self, tracklist):
        assert tracklist.add_track("Test") == True
        assert tracklist.add_track("Another") == True
        assert tracklist.list_tracks() == ["Test", "Another"]
    
    def test_list_tracks_returns_non_duplicates_for_multiple_added_tracks(self, tracklist):
        tracklist.add_track("Test")
        tracklist.add_track("Test2")
        tracklist.add_track("Test2")
        tracklist.add_track("Test2")
        tracklist.add_track("Test3")
        tracklist.add_track("Test3")

        assert tracklist.list_tracks() == ["Test", "Test2", "Test3"]