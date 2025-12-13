public class Rating {
    private int userID;
    private int movieID;
    private int scoreRating;
    private long timestamp;
    
    public Rating(int userID, int movieID, int scoreRating, long timestamp) {
        this.userID = userID;
        this.movieID = movieID;
        this.scoreRating = scoreRating;
        this.timestamp = timestamp;
    }

    public int getUserID() {
        return userID;
    }

    public void setUserID(int userID) {
        this.userID = userID;
    }

    public int getMovieID() {
        return movieID;
    }

    public void setMovieID(int movieID) {
        this.movieID = movieID;
    }

    public int getScoreRating() {
        return scoreRating;
    }

    public void setScoreRating(int scoreRating) {
        this.scoreRating = scoreRating;
    }

    public long getTimestamp() {
        return timestamp;
    }

    public void setTimestamp(long timestamp) {
        this.timestamp = timestamp;
    }

    @Override
    public String toString() {
        return "Rating[" + userID +
                ", " + movieID +
                ", " + scoreRating +
                ", " + timestamp + "]";
    }
}
