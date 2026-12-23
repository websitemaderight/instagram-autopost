# Maps a moment in the raw voiceover (vo.mp3) to the Reel's own clock. Small pauses are added so each website stays on screen long enough.
CUT=.2; GAPS=[(18.28,.45),(19.03,.45),(19.85,.35),(21.42,.5)]; DUR=47.8
def V(x): return x-CUT+sum(g for p,g in GAPS if x>p)
