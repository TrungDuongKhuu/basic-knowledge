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
        HashMap <Integer, Movie> tableMovie = getMoviebyID();
        for(Rating tempRating : getRating()){
            if(tempRating.getUserIDRating()==userId && tempRating.getRating() >= rating){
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
        int ratingCheck = 0; 
        for (Rating tempRating : getRating()){
            if(tempRating.getUserIDRating() == userId && tempRating.getFlimIDRating() == moveId){
                ratingCheck = tempRating.getRating();
                break;
            }
        }
        for(Rating tempRating : getRating()){
            if(tempRating.getFlimIDRating() == moveId && tempRating.getUserIDRating() != userId && tempRating.getRating() == ratingCheck){
                User person = tableUser.get(tempRating.getUserIDRating());
                result.add(person);
            }
        }
        return result; /* change here */
    }

    // Requirement 4
    public ArrayList<String> findMoviesNameHavingSameReputation() {
        HashMap <Integer, Integer> table = new HashMap<>(); 
        HashSet <Movie> movies = new HashSet<>();
        ArrayList <String> result = new ArrayList<>();
        
        for (Movie tempMovie : getMovies()){
            table.put(tempMovie.getId(), 0);
        }
        for(Rating tempRating: getRating()){
            if(tempRating.getRating() > 3){
                table.put(tempRating.getFlimIDRating(), table.get(tempRating.getFlimIDRating())+1);
            }
        }
        for(Map.Entry<Integer, Integer> temp : table.entrySet()){
            if(temp.getValue() >= 2){
                for (Movie tempMovie : getMovies()){
                    if(tempMovie.getId()==temp.getKey()){
                        movies.add(tempMovie);
                    }
                }
            }
        }
        for(Movie tempMovie : movies){
            result.add(tempMovie.getName());
        }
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

        for(Rating tempRating : getRating()){
            if(tempRating.getRating() == rating){
                User tempUser = tableUser.get(tempRating.getUserIDRating());
                if(tempUser.getOccupation().equals(occupation) && tempUser.getGender().equals(gender)){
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
    // public ArrayList<String> findMoviesMatchLatestMovieOf(int userId, int rating, int k) {
    //     /* code here */
    //     HashMap<Integer, Movie> tableMovie = getMoviebyID();
    //     HashMap<Integer, User> tableUser = getUserbyID();
    //     HashSet<String> nameMovie = new HashSet<>();
    //     ArrayList<String> genresOfUser = new ArrayList<>();
    //     int lastMovieId = -1;
    //     long maxTime = -1;

    //     List<Movie> latestMovies = new ArrayList<>();

    //     User person = tableUser.get(userId);
    //     if (person != null) {
    //         String genderUser = person.getGender();


    //         for (Rating tempRating : getRating()) {
    //             if (tempRating.getUserIDRating() == userId && tempRating.getTimestamps() >= maxTime
    //                     && tempRating.getRating() >= rating) {
    //                 maxTime = tempRating.getTimestamps();
    //                 lastMovieId = tempRating.getFlimIDRating();
    //             }
    //         }


    //         for (Rating tempRating : getRating()) {
    //             if (tempRating.getUserIDRating() != userId && tempRating.getTimestamps() == maxTime
    //                     && tempRating.getRating() >= rating && tempUser.getGender().equals(genderUser)) {
    //                 Movie tempMovie = tableMovie.get(tempRating.getFlimIDRating());
    //                 if (tempMovie != null) {
    //                     latestMovies.add(tempMovie);
    //                 }
    //             }
    //         }

    //         if (lastMovieId != -1) {

    //             for (Movie movie : getMovies()) {
    //                 if (movie.getId() == lastMovieId) {
    //                     genresOfUser.addAll(movie.getGenres());
    //                 }
    //             }

    //             for (Movie tempMovie : latestMovies) {
    //                 User tempUser = tableUser.get(tempMovie.getUserId());
    //                 if (tempUser != null && tempUser.getGender().equals(genderUser)) {
    //                     if (isContainsGenres(genresOfUser, tempMovie.getGenres())) {
    //                         nameMovie.add(tempMovie.getName());
    //                     }
    //                 }
    //             }
    //         }
    //     }
    //     ArrayList<String> result = copyAndSortAphabet(nameMovie, k);
    //     return result; /* change here */
    // }
    public ArrayList<String> findMoviesMatchLatestMovieOf(int userId, int rating, int k) {
        /* code here */
        HashMap <Integer, Movie> tableMovie = getMoviebyID();
        HashMap <Integer, User> tableUser = getUserbyID();
        HashSet <String> nameMovie = new HashSet<>(); 

        User person = tableUser.get(userId);
        if (person != null) {
            String genderUser = person.getGender();
            HashMap <Integer, ArrayList<String>> genresOfUser = new HashMap<>();
            long maxTime = -1;
    
            for (Rating tempRating : getRating()) {
                if (tempRating.getUserIDRating() == userId && tempRating.getTimestamps() > maxTime && tempRating.getRating() >= rating) {
                    maxTime = tempRating.getTimestamps();
                }
            }
            ArrayList<Integer> allLastMovie = new ArrayList<>();
            for (Rating tempRating : getRating()) {
                if (tempRating.getUserIDRating() == userId && tempRating.getTimestamps() == maxTime && tempRating.getRating() >= rating) {
                    maxTime = tempRating.getTimestamps();
                    allLastMovie.add(tempRating.getFlimIDRating());
                }
            }

            for (Movie movie : getMovies()) {
                if (allLastMovie.contains(movie.getId())) {
                    genresOfUser.put(movie.getId(), movie.getGenres());
                }
            }

            for (Rating tempRating : getRating()) {
                if (tempRating.getRating() >= rating) {
                    User tempUser = tableUser.get(tempRating.getUserIDRating());
                    if (tempUser != null && tempUser.getGender().equals(genderUser) && tempUser.getId() != userId) {
                        Movie tempMovie = tableMovie.get(tempRating.getFlimIDRating());
                        if(tempMovie != null && genresOfUser.containsKey(tempMovie.getId())){
                            ArrayList<String> tempGen = genresOfUser.get(tempMovie.getId());
                            if (isContainsGenres(tempGen, tempMovie.getGenres())) {
                            nameMovie.add(tempMovie.getName());
                        }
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

    private boolean isContainsGenres( ArrayList<String> a, ArrayList<String> b) {
        for (String c : b) {
            if (a.contains(c)) {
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

    private ArrayList<String> copyAndSortAphabet(HashSet<String> a, int k) {
        ArrayList<String> result = new ArrayList<>(a);
        sortByName(result);
        
        // Ensure that k is not greater than the size of the list
        int endIndex = Math.min(k, result.size());
    
        return new ArrayList<>(result.subList(0, endIndex));
    }
}