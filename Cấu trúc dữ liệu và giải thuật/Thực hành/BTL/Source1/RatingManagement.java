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
        /* code here */
        ArrayList<Rating> result = new ArrayList<>();
        boolean firstLineSkipped = false;
        try {
            File file = new File(ratingPath);
            Scanner sc = new Scanner(file);
            while (sc.hasNextLine()){
                String tempString = sc.nextLine();
                if(!firstLineSkipped){
                    firstLineSkipped = true;
                    continue;
                }
                String[] split = tempString.split(","); 
                result.add(new Rating(Integer.parseInt(split[0]), Integer.parseInt(split[1]), Integer.parseInt(split[2]), Long.parseLong(split[3])));
            }
            sc.close();
        }catch (FileNotFoundException e){
            e.printStackTrace();
        }
        return result; /* change here */
    }

    private ArrayList<Movie> loadMovies(String moviePath) {
        /* code here */
        ArrayList<Movie> result = new ArrayList<>();
        boolean firstLineSkipped = false;
        try {
            File file = new File(moviePath);
            Scanner sc = new Scanner(file);
            while (sc.hasNextLine()){
                String tempString = sc.nextLine();
                if(!firstLineSkipped){
                    firstLineSkipped = true;
                    continue;
                }
                String[] split = tempString.split(","); 
                String[] allGenres = split[2].split("-");
                ArrayList<String> genres = new ArrayList<>(Arrays.asList(allGenres)); 
                result.add(new Movie(Integer.parseInt(split[0]), split[1], genres));
            }
            sc.close();
        }catch (FileNotFoundException e){
            e.printStackTrace();
        }
        return result; /* change here */
    }

    private ArrayList<User> loadUsers(String userPath) {
        /* code here */
        ArrayList<User> result = new ArrayList<>();
        boolean firstLineSkipped = false;
        try {
            File file = new File(userPath);
            Scanner sc = new Scanner(file);
            while (sc.hasNextLine()){
                String tempString = sc.nextLine();
                if(!firstLineSkipped){
                    firstLineSkipped = true;
                    continue;
                }
                String[] split = tempString.split(","); 
                result.add(new User(Integer.parseInt(split[0]), split[1], Integer.parseInt(split[2]), split[3], split[4]));
            }
            sc.close();
        }catch (FileNotFoundException e){
            e.printStackTrace();
        }
        return result; /* change here */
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
        /* code here */
        ArrayList<Movie> result = new ArrayList<>();
        HashMap <Integer, Movie> tableMovie = getMoviebyID();
        for(Rating tempRating : getRating()){
            if(tempRating.getUserIDRating() == userId && tempRating.getRating() >= rating){
                Movie tempMovie = tableMovie.get(tempRating.getFlimIDRating());
                result.add(tempMovie);
            }
        }
        sortByMovieName(result);
        return result; /* change here */
    }

    // Requirement 3
    public ArrayList<User> findUsersHavingSameRatingWithUser(int userId, int moveId) {
        /* code here */
        ArrayList <User> result = new ArrayList<>(); 
        HashMap <Integer, User> tableUser = getUserbyID();
        int ratingCheck = -1; 
        for (Rating tempRating : getRating()){
            if(tempRating.getUserIDRating() == userId && tempRating.getFlimIDRating() == moveId){
                ratingCheck = tempRating.getRating();
                break;
            }
        }
        if(ratingCheck != -1){
            for(Rating tempRating : getRating()){
                if(tempRating.getFlimIDRating() == moveId && tempRating.getUserIDRating() != userId && tempRating.getRating() == ratingCheck){
                    User person = tableUser.get(tempRating.getUserIDRating());
                    result.add(person);
                }
            }
        }
        return result; /* change here */
    }

    // Requirement 4
    public ArrayList<String> findMoviesNameHavingSameReputation() {
        HashMap <Integer, Integer> tableCount = new HashMap<>(); 
        HashMap <Integer, Movie> tableMovie = getMoviebyID();
        HashSet <String> nameMovie = new HashSet<>();
        
        for (Movie tempMovie : getMovies()){
            tableCount.put(tempMovie.getId(), 0);
        }

        for(Rating tempRating: getRating()){
            if(tempRating.getRating() > 3){
                tableCount.put(tempRating.getFlimIDRating(), tableCount.get(tempRating.getFlimIDRating())+1);
            }
        }

        for(Map.Entry<Integer, Integer> temp : tableCount.entrySet()){
            if(temp.getValue() >= 2){
                Movie tempMovie = tableMovie.get(temp.getKey());
                nameMovie.add(tempMovie.getName());
            }
        }

        ArrayList <String> result = new ArrayList<>(nameMovie);
        sortByName(result);
        return result; /* change here */
    }

    // @Requirement 5
    public ArrayList<String> findMoviesMatchOccupationAndGender(String occupation, String gender, int k,
            int rating) {
        /* code here */
        HashMap <Integer, Movie> tableMovie = getMoviebyID();
        HashMap <Integer, User> tableUser = getUserbyID();
        HashSet <String> nameMovie = new HashSet<>(); 

        for (Rating tempRating : getRating()) {
            if (tempRating.getRating() == rating) {
                User tempUser = tableUser.get(tempRating.getUserIDRating());
                if (tempUser.getOccupation().equals(occupation) && tempUser.getGender().equals(gender)) {
                    Movie tempMovie = tableMovie.get(tempRating.getFlimIDRating());
                    nameMovie.add(tempMovie.getName());
                }
            }
        }
        ArrayList <String> result = copyAndSortAphabet(nameMovie, k);
        return result;
    }

    // @Requirement 6
    public ArrayList<String> findMoviesByOccupationAndLessThanRating(String occupation, int k, int rating) {
        /* code here */
        HashMap <Integer, Movie> tableMovie = getMoviebyID();
        HashMap <Integer, User> tableUser = getUserbyID();
        HashSet <String> nameMovie = new HashSet<>(); 

        for(Rating tempRating : getRating()){
            if(tempRating.getRating() < rating){
                User tempUser = tableUser.get(tempRating.getUserIDRating());
                if(tempUser.getOccupation().equals(occupation)){
                    Movie tempMovie = tableMovie.get(tempRating.getFlimIDRating());
                    nameMovie.add(tempMovie.getName());
                }
            }
        }
        ArrayList <String> result = copyAndSortAphabet(nameMovie, k);
        return result ; /* change here */
    }

    // @Requirement 7
    public ArrayList<String> findMoviesMatchLatestMovieOf(int userId, int rating, int k) {
        /* code here */
        HashMap <Integer, Movie> tableMovie = getMoviebyID();
        HashMap <Integer, User> tableUser = getUserbyID();
        HashSet <String> nameMovie = new HashSet<>(); 

        User person = tableUser.get(userId);
  
        String genderUser = person.getGender();
        ArrayList<String> genresOfUser = new ArrayList<>();
        int lastMovieId = -1;
        long maxTime = -1;
    
        for (Rating tempRating : getRating()) {
            if (tempRating.getUserIDRating() == userId && tempRating.getTimestamps() > maxTime && tempRating.getRating() >= rating) {
                maxTime = tempRating.getTimestamps();
                lastMovieId = tempRating.getFlimIDRating();
            }
        }
    
        if (lastMovieId != -1) {
            for (Movie movie : getMovies()) {
                if (movie.getId() == lastMovieId) {
                    genresOfUser.addAll(movie.getGenres());
                }
            }
    
            for (Rating tempRating : getRating()) {
                if (tempRating.getRating() >= rating) {
                    User tempUser = tableUser.get(tempRating.getUserIDRating());
                    if (tempUser.getGender().equals(genderUser) && tempUser.getId() != userId) {
                        Movie tempMovie = tableMovie.get(tempRating.getFlimIDRating());
                        if (isContainsGenres(genresOfUser, tempMovie.getGenres())) {
                            nameMovie.add(tempMovie.getName());
                        }
                    }
                }
            }
        }
        ArrayList <String> result = copyAndSortAphabet(nameMovie, k);
        return result; /* change here */
    }


    private void sortByMovieName(ArrayList<Movie> movies) {
        Comparator<Movie> movieNameComparator = new Comparator<Movie>() {
            @Override
            public int compare(Movie movie1, Movie movie2) {
                return movie1.getName().compareTo(movie2.getName());
            }
        };
        Collections.sort(movies, movieNameComparator);
    }

    private void sortByName(ArrayList<String> name) {
        Comparator<String> movieNameComparator = new Comparator<String>() {
            @Override
            public int compare(String movie1, String movie2) {
                return movie1.compareTo(movie2);
            }
        };
        Collections.sort(name, movieNameComparator);
    }

    private boolean isContainsGenres(ArrayList <String> a, ArrayList <String> b){
        for(String temp: b){
            if(a.contains(temp)){
                return true;
            }
        }
        return false;
    }

    private HashMap<Integer, Movie> getMoviebyID(){
        HashMap<Integer, Movie> tableMovie = new HashMap<>();
        for (Movie flim : getMovies()){
            tableMovie.put(flim.getId(), flim);
        }
        return tableMovie;
    }

    private HashMap<Integer, User> getUserbyID(){
        HashMap<Integer, User> tableUser = new HashMap<>();
        for (User person : getUsers()){
            tableUser.put(person.getId(), person);
        }
        return tableUser;
    }

    private ArrayList<String> copyAndSortAphabet(HashSet<String> a, int k){
        ArrayList <String> result = new ArrayList<>(a);
        int size = Math.min(k, result.size());
        sortByName(result);
        return new ArrayList<>(result.subList(0, size));
    }
}