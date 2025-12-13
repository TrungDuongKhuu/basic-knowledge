public class Rating {
    private int userIDRating; 
    private int flimIDRating; 
    private int rating; 
    private long timestamps; 

    public Rating (int userId,int movieId, int rating, long timestamps){
        this.userIDRating = userId;
        this.flimIDRating = movieId;
        this.rating = rating;
        this.timestamps = timestamps;
    }
    public int getUserIDRating() {
        return userIDRating;
    }

    public int getFlimIDRating() {
        return flimIDRating;
    }

    public int getRating() {
        return rating;
    }

    public long getTimestamps() {
        return timestamps;
    }

    public void setUserIDRating(int userIDRating) {
        this.userIDRating = userIDRating;
    }

    public void setFlimIDRating(int flimIDRating) {
        this.flimIDRating = flimIDRating;
    }

    public void setRating(int rating) {
        this.rating = rating;
    }

    public void setTimestamps(long timestamps) {
        this.timestamps = timestamps;
    }

    public String toString(){
        return "Rating["+userIDRating+", "+flimIDRating+", "+rating+", "+timestamps+"]";
    }
}
