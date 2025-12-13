import java.io.IOException;
import java.util.*;

import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.*;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

public class Task01 {

    // ==============================================
    // PASS 1: Nhóm khách hàng theo ngày mua hàng
    // ==============================================
    public static class Pass1Mapper extends Mapper<Object, Text, Text, Text> {
        private Text dateKey = new Text();
        private Text memberId = new Text();

        public void map(Object key, Text value, Context context) 
                throws IOException, InterruptedException {
            String[] parts = value.toString().split(",");
            if (parts.length >= 2 && !parts[0].equals("Member_number")) {
                dateKey.set(parts[1].trim());  // Lấy ngày
                memberId.set(parts[0].trim()); // Lấy ID khách hàng
                context.write(dateKey, memberId);
            }
        }
    }

    public static class Pass1Reducer extends Reducer<Text, Text, Text, Text> {
        public void reduce(Text key, Iterable<Text> values, Context context) 
                throws IOException, InterruptedException {
            
            // Sử dụng Set để loại bỏ trùng lặp
            Set<String> uniqueMembers = new HashSet<>();
            for (Text val : values) {
                uniqueMembers.add(val.toString());
            }
            
            // Xuất dạng: Ngày    Danh_sách_khách_hàng
            String membersStr = String.join(",", uniqueMembers);
            context.write(key, new Text(membersStr));
        }
    }

    // ==============================================
    // PASS 2: Đếm tần suất các cặp khách hàng
    // ==============================================
    public static class Pass2Mapper extends Mapper<Object, Text, Text, IntWritable> {
        private Text pairKey = new Text();
        private final static IntWritable one = new IntWritable(1);

        public void map(Object key, Text value, Context context) 
                throws IOException, InterruptedException {
            
            // Đầu vào từ Pass1: Ngày    Khách_hàng_1,Khách_hàng_2,...
            String[] parts = value.toString().split("\t");
            if (parts.length == 2) {
                String[] members = parts[1].split(",");
                
                // Sinh tất cả các cặp có thể
                for (int i = 0; i < members.length; i++) {
                    for (int j = i + 1; j < members.length; j++) {
                        // Đảm bảo cặp có thứ tự (A,B ≡ B,A)
                        String pair = members[i].compareTo(members[j]) < 0 ? 
                                    members[i] + "," + members[j] : 
                                    members[j] + "," + members[i];
                        
                        context.write(new Text(pair), one);
                    }
                }
            }
        }
    }

    public static class Pass2Reducer extends Reducer<Text, IntWritable, Text, IntWritable> {
        private int minSupport;

        @Override
        protected void setup(Context context) {
            Configuration conf = context.getConfiguration();
            minSupport = conf.getInt("min.support", 2); // Ngưỡng mặc định
        }

        public void reduce(Text key, Iterable<IntWritable> values, Context context) 
                throws IOException, InterruptedException {
            
            // Tính tổng tần suất
            int sum = 0;
            for (IntWritable val : values) {
                sum += val.get();
            }
            
            // Chỉ xuất các cặp đạt ngưỡng
            if (sum >= minSupport) {
                context.write(key, new IntWritable(sum));
            }
        }
    }

    // ==============================================
    // MAIN DRIVER
    // ==============================================
    public static void main(String[] args) throws Exception {
        if (args.length != 3) {
            System.err.println("Usage: Task01 <input> <output> <min_support>");
            System.exit(1);
        }

        Configuration conf = new Configuration();
        conf.setInt("min.support", Integer.parseInt(args[2]));

        // ===== PASS 1 CONFIG =====
        Job job1 = Job.getInstance(conf, "Customer Grouping by Date");
        job1.setJarByClass(Task01.class);
        job1.setMapperClass(Pass1Mapper.class);
        job1.setReducerClass(Pass1Reducer.class);
        job1.setOutputKeyClass(Text.class);
        job1.setOutputValueClass(Text.class);
        FileInputFormat.addInputPath(job1, new Path(args[0]));
        FileOutputFormat.setOutputPath(job1, new Path(args[1] + "/temp"));

        if (!job1.waitForCompletion(true)) {
            System.exit(1);
        }

        // ===== PASS 2 CONFIG =====
        Job job2 = Job.getInstance(conf, "Frequent Customer Pairs");
        job2.setJarByClass(Task01.class);
        job2.setMapperClass(Pass2Mapper.class);
        job2.setReducerClass(Pass2Reducer.class);
        job2.setOutputKeyClass(Text.class);
        job2.setOutputValueClass(IntWritable.class);
        FileInputFormat.addInputPath(job2, new Path(args[1] + "/temp"));
        FileOutputFormat.setOutputPath(job2, new Path(args[1] + "/final"));

        System.exit(job2.waitForCompletion(true) ? 0 : 1);
    }
}