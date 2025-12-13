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
            return null;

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
                if(split.length >= 3){
                    String[] allGenres = split[2].split("-");
                    ArrayList<String> genres = new ArrayList<>(Arrays.asList(allGenres)); 
                    result.add(new Movie(Integer.parseInt(split[0]), split[1], genres));
                }else{
                    sc.close();
                    return null;
                }
            }
            sc.close();
        }catch (FileNotFoundException e){
            e.printStackTrace();
            return null;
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
            return null;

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
        for(Rating tempRating : getRating()){
            if(tempRating.getUserIDRating()==userId && tempRating.getRating() >= rating){
                for(Movie tempMovie : getMovies()){
                    if(tempMovie.getId() == tempRating.getFlimIDRating()){
                        result.add(tempMovie);
                    }
                }
            }
        }
        sortByMovieName(result);
        return result; /* change here */
    }

    // Requirement 3
    public ArrayList<User> findUsersHavingSameRatingWithUser(int userId, int moveId) {
        /* code here */
        ArrayList <User> result = new ArrayList<>(); 
        int ratingCheck = 0; 
        for (Rating tempRating : getRating()){
            if(tempRating.getUserIDRating() == userId && tempRating.getFlimIDRating() == moveId){
                ratingCheck = tempRating.getRating();
                break;
            }
        }
        for(Rating tempRating : getRating()){
            if(tempRating.getFlimIDRating() == moveId && tempRating.getFlimIDRating()!= userId && tempRating.getRating() == ratingCheck){
                for(User tempUser : getUsers()){
                    if(tempUser.getId() == tempRating.getUserIDRating() && tempUser.getId() != userId){
                        result.add(tempUser);
                    }
                }
            }
        }
        return result; /* change here */
    }

    // Requirement 4
    public ArrayList<String> findMoviesNameHavingSameReputation() {
        HashMap <Integer, Integer> table = new HashMap<>(); 
        ArrayList <Movie> movies = new ArrayList<>();
        ArrayList <String> result = new ArrayList<>();
        for (Movie tempMovie : getMovies()){
            table.put(tempMovie.getId(), 0);
        }
        for(Rating tempRating: getRating()){
            if(tempRating.getRating() > 3){
                table.put(tempRating.getFlimIDRating(), table.get(tempRating.getFlimIDRating())+1);
            }
        }
        for(Map.Entry<Integer, Integer> entry : table.entrySet()){
            if(entry.getValue() >= 2){
                for (Movie tempMovie : getMovies()){
                    if(tempMovie.getId()==entry.getKey()){
                        movies.add(tempMovie);
                    }
                }
            }
        }
        sortByMovieName(movies);
        for(Movie tempMovie : movies){
            result.add(tempMovie.getName());
        }
        return result; /* change here */
    }

    // @Requirement 5
    public ArrayList<String> findMoviesMatchOccupationAndGender(String occupation, String gender, int k,
            int rating) {
        /* code here */
        HashMap <Integer, Movie> tableMovie = new HashMap<>();
        HashMap <Integer, User> tableUser = new HashMap<>();
        HashSet <String> nameMovie = new HashSet<>(); 

        for (Movie flim : getMovies()){
            tableMovie.put(flim.getId(), flim);
        }
        for (User person : getUsers()){
            tableUser.put(person.getId(), person);
        }

        for(Rating tempRating : getRating()){
            if(tempRating.getRating() == rating){
                User tempUser = tableUser.get(tempRating.getUserIDRating());
                if(tempUser.getOccupation().equals(occupation) && tempUser.getGender().equals(gender)){
                    Movie tempMovie = tableMovie.get(tempRating.getFlimIDRating());
                    nameMovie.add(tempMovie.getName());
                }
            }
        }
        ArrayList <String> result = new ArrayList<>(nameMovie);
        sortByName(result);
        return result = new ArrayList<>(result.subList(0, k));
    }

    // @Requirement 6
    public ArrayList<String> findMoviesByOccupationAndLessThanRating(String occupation, int k, int rating) {
        /* code here */
        HashMap <Integer, Movie> tableMovie = new HashMap<>();
        HashMap <Integer, User> tableUser = new HashMap<>();
        HashSet <String> nameMovie = new HashSet<>(); 

        for (Movie flim : getMovies()){
            tableMovie.put(flim.getId(), flim);
        }
        for (User person : getUsers()){
            tableUser.put(person.getId(), person);
        }

        for(Rating tempRating : getRating()){
            if(tempRating.getRating() < rating){
                User tempUser = tableUser.get(tempRating.getUserIDRating());
                if(tempUser.getOccupation().equals(occupation)){
                    Movie tempMovie = tableMovie.get(tempRating.getFlimIDRating());
                    nameMovie.add(tempMovie.getName());
                }
            }
        }
        ArrayList <String> result = new ArrayList<>(nameMovie);
        sortByName(result);
        return result = new ArrayList<>(result.subList(0, k)); /* change here */
    }

    // @Requirement 7
    public ArrayList<String> findMoviesMatchLatestMovieOf(int userId, int rating, int k) {
        /* code here */
        HashMap <Integer, Movie> tableMovie = new HashMap<>();
        HashMap <Integer, User> tableUser = new HashMap<>();
        HashSet <String> nameMovie = new HashSet<>(); 
        for (Movie flim : getMovies()){
            tableMovie.put(flim.getId(), flim);
        }
        for (User person : getUsers()){
            tableUser.put(person.getId(), person);
        }

        User person = tableUser.get(userId);
        String genderUser = person.getGender();
        ArrayList<String> genresOfUser = new ArrayList<>();
        int lastMovieId = -1;
        long maxTime = 0;

        for(Rating tempRating : getRating()){
            if(tempRating.getUserIDRating() == userId && tempRating.getTimestamps() > maxTime && tempRating.getRating() >= rating){
                maxTime = tempRating.getTimestamps();
                lastMovieId = tempRating.getFlimIDRating();
            }
        }

        for(Movie movie : getMovies()){
            if(movie.getId() == lastMovieId){
                genresOfUser.addAll(movie.getGenres());
            }
        }

        for(Rating tempRating : getRating()){   
            if(tempRating.getRating() >= rating){
                User tempUser = tableUser.get(tempRating.getUserIDRating());
                if(tempUser.getGender().equals(genderUser) && tempUser.getId() != userId){
                    Movie tempMovie = tableMovie.get(tempRating.getFlimIDRating());
                    if(isContainsGenres(genresOfUser, tempMovie.getGenres())){
                        nameMovie.add(tempMovie.getName());
                    }

                }
            }
        }
        ArrayList <String> result = new ArrayList<>(nameMovie);
        sortByName(result);
        return result = new ArrayList<>(result.subList(0, k)); /* change here */
    }


    public static void sortByMovieName(ArrayList<Movie> movies) {
        Comparator<Movie> movieNameComparator = new Comparator<Movie>() {
            @Override
            public int compare(Movie movie1, Movie movie2) {
                return movie1.getName().compareTo(movie2.getName());
            }
        };
        Collections.sort(movies, movieNameComparator);
    }

    public static void sortByName(ArrayList<String> name) {
        Comparator<String> movieNameComparator = new Comparator<String>() {
            @Override
            public int compare(String movie1, String movie2) {
                return movie1.compareTo(movie2);
            }
        };
        Collections.sort(name, movieNameComparator);
    }

    public static boolean isContainsGenres(ArrayList <String> a, ArrayList <String> b){
        for(String temp: b){
            if(a.contains(temp)){
                return true;
            }
        }
        return false;
    }
}