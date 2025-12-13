import java.util.*;
import java.io.*;

public class RatingManagement {
    private ArrayList<Rating> ratings;
    private ArrayList<Movie> movies;
    private ArrayList<User> users;

    // @Requirement 1
    public RatingManagement(String moviePath, String ratingPath, String userPath) {
        this.movies = loadMovies(moviePath);
        this.users = loadUsers(userPath);
        this.ratings = loadEdgeList(ratingPath);
    }

    private ArrayList<Rating> loadEdgeList(String ratingPath) {
        ArrayList<Rating> ratings = new ArrayList<>();
        try {
            Scanner sc = new Scanner(new File(ratingPath));
            // Skip the first line
            if (sc.hasNextLine()) {
                sc.nextLine();
            }

            while (sc.hasNextLine()) {
                String line = sc.nextLine();
                String[] data = line.split(",");

                int userID = Integer.parseInt(data[0].trim());
                int movieID = Integer.parseInt(data[1].trim());
                int scoreRating = Integer.parseInt(data[2].trim());
                long timestamp = Long.parseLong(data[3].trim());

                Rating rating = new Rating(userID, movieID, scoreRating, timestamp);
                ratings.add(rating);
            }
        } catch (FileNotFoundException e) {
            e.printStackTrace();
        }

        return ratings;
    }

    private ArrayList<Movie> loadMovies(String moviePath) {
        ArrayList<Movie> movies = new ArrayList<>();

        try {
            Scanner sc = new Scanner(new File(moviePath));
            // skip the first line
            if (sc.hasNextLine()) {
                sc.nextLine();
            }

            while (sc.hasNextLine()) {
                String line = sc.nextLine();
                String[] data = line.split(",");

                int movieID = Integer.parseInt(data[0].trim());
                String movieName = data[1].trim();
                String[] genreArray = data[2].trim().split("-");
                ArrayList<String> genres = new ArrayList<>();
                for (String genre : genreArray) {
                    genres.add(genre);
                }

                Movie movie = new Movie(movieID, movieName, genres);
                movies.add(movie);
            }
        } catch (FileNotFoundException e) {
            e.printStackTrace();
        }
        return movies;
    }

    private ArrayList<User> loadUsers(String userPath) {
        ArrayList<User> users = new ArrayList<>();

        try {
            Scanner sc = new Scanner(new File(userPath));
            // skip the first line
            if (sc.hasNextLine()) {
                sc.nextLine();
            }

            while (sc.hasNextLine()) {
                String line = sc.nextLine();
                String[] data = line.split(",");

                int userID = Integer.parseInt(data[0].trim());
                String gender = data[1].trim();
                int age = Integer.parseInt(data[2].trim());
                String occupation = data[3].trim();
                String zipCode = data[4].trim();

                User user = new User(userID, gender, age, occupation, zipCode);
                users.add(user);
            }
        } catch (FileNotFoundException e) {
            e.printStackTrace();
        }

        return users;
    }

    public ArrayList<Movie> getMovies() {
        return movies;
    }

    public ArrayList<User> getUsers() {
        return users;
    }

    public ArrayList<Rating> getRating() {
        return ratings;
    }

    // @Requirement 2
    public ArrayList<Movie> findMoviesByNameAndMatchRating(int userId, int rating) {
        HashSet<Integer> listIdMovies = new HashSet<>();
        for (Rating rate : getRating()) {
            if (rate.getUserID() == userId) {
                if (rate.getScoreRating() >= rating) {
                    listIdMovies.add(rate.getMovieID());
                }
            }
        }

        ArrayList<Movie> result = new ArrayList<>();
        for (Movie m : getMovies()) {
            if (listIdMovies.contains(m.getId())) {
                result.add(m);
            }
        }
        
        Collections.sort(result, Comparator.comparing(Movie::getName));
        return result;
    }

    // Requirement 3
    public ArrayList<User> findUsersHavingSameRatingWithUser(int userId, int movieId) {
        int ratingOfInput = 0;
        for (Rating rate : getRating()) {
            if (rate.getMovieID() == movieId && rate.getUserID() == userId) {
                ratingOfInput = rate.getScoreRating();
                break;
            }
        }
        ArrayList<User> result = new ArrayList<>();
        for (Rating rate : getRating()) {
            if (rate.getScoreRating() == ratingOfInput) {
                if (rate.getMovieID() == movieId && rate.getUserID() != userId) {
                    result.add(getUserFromRating(rate));
                }
            }
        }

        return result;
    }

    // Requirement 4 
    public ArrayList<String> findMoviesNameHavingSameReputation() {
        HashMap<Integer, Integer> movie_FavouriteCount = new HashMap<>();

        for (Rating rate : getRating()) {
            if (rate.getScoreRating() > 3) {
                int movieId = rate.getMovieID();
                int count = movie_FavouriteCount.getOrDefault(movieId, 0);
                movie_FavouriteCount.put(movieId, count + 1);
            }
        }

        ArrayList<String> result = new ArrayList<>();
        for (Movie m : movies) {
            if (movie_FavouriteCount.getOrDefault(m.getId(), 0) >= 2) {
                result.add(m.getName());
            }
        }

        Collections.sort(result);

        return result;
    }

    // @Requirement 5
    public ArrayList<String> findMoviesMatchOccupationAndGender(String occupation, String gender, int k,
            int rating) {
        HashSet<Integer> listIdMovies = new HashSet<>();
        for (Rating rate : ratings) {
            if (rate.getScoreRating() == rating) {
                User tempUser = getUserFromRating(rate);
                if (tempUser.getOccupation().equals(occupation) && tempUser.getGender().equals(gender)) {
                    listIdMovies.add(rate.getMovieID());
                }
            }
        }

        ArrayList<String> result = new ArrayList<>();
        for (Movie m : getMovies()) {
            if (listIdMovies.contains(m.getId())) {
                result.add(m.getName());
            }
        }

        Collections.sort(result);
        return new ArrayList<String>(result.subList(0,k));
    }

    private User getUserFromRating(Rating rate) {
        for (User u : users) {
            if (u.getId() == rate.getUserID()) {
                return u;
            }
        }
        return null;
    }

    // @Requirement 6
    public ArrayList<String> findMoviesByOccupationAndLessThanRating(String occupation, int k, int rating) {
        HashSet<Integer> listIdMovies = new HashSet<>();

        for (Rating rate : ratings) {
            if (rate.getScoreRating() < rating) {
                User tempUser = getUserFromRating(rate);
                if (tempUser.getOccupation().equals(occupation)) {
                    listIdMovies.add(rate.getMovieID());
                }
            }
        }

        ArrayList<String> result = new ArrayList<>();
        for (Movie m : getMovies()) {
            if (listIdMovies.contains(m.getId())) {
                result.add(m.getName());
            }
        }

        Collections.sort(result);
        return new ArrayList<String>(result.subList(0,k));
    }

    // @Requirement 7
    public ArrayList<String> findMoviesMatchLatestMovieOf(int userId, int rating, int k) {
        HashMap<Integer, User> id_user = new HashMap<>();
        for (User u : getUsers()) {
            id_user.put(u.getId(), u);
        }

        HashMap<Integer, Movie> id_movie = new HashMap<>();
        for (Movie m : getMovies()) {
            id_movie.put(m.getId(), m);
        }

        long lastestTime = 0;
        Rating lastestRate = null;
        User sourceUser = null;
        ArrayList<String> sourceGenres = null;

        for (Rating rate : ratings) {
            if (rate.getUserID() == userId && lastestTime < rate.getTimestamp() && rate.getScoreRating() >= rating) {
                lastestTime = rate.getTimestamp();
                lastestRate = rate;
            }
        }
        sourceUser = id_user.get(lastestRate.getUserID());
        sourceGenres = id_movie.get(lastestRate.getMovieID()).getGenres();

        HashSet<String> listNameMovies = new HashSet<>();

        for (Rating rate : ratings) {
            if (rate.getScoreRating() >= rating) {
                User targetUser = id_user.get(rate.getUserID());
                if (targetUser.getGender().equals(sourceUser.getGender()) && targetUser.getId() != userId) {
                    Movie targetMovie = id_movie.get(rate.getMovieID());
                    if (checkContainsGernes(sourceGenres, targetMovie)) {
                        listNameMovies.add(targetMovie.getName());
                    }
                }
            }

        }

        ArrayList<String> result = new ArrayList<>(listNameMovies);
        Collections.sort(result);
        return new ArrayList<String>(result.subList(0,k));
    }

    private boolean checkContainsGernes(ArrayList<String> sourceGenres, Movie targetMovie){
        for (String genres : sourceGenres) {
            if (targetMovie.getGenres().contains(genres)) {
                return true;
            }
        }
        return false;
    }
}