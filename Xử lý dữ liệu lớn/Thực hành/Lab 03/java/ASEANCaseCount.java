import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.mapreduce.Mapper;
import org.apache.hadoop.mapreduce.Reducer;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;
import java.io.IOException;

public class ASEANCaseCount {

    public static class ASEANMapper extends Mapper<Object, Text, Text, IntWritable> {
        private final Text countryKey = new Text();
        private final IntWritable caseCount = new IntWritable();

        @Override
        public void map(Object key, Text value, Context context) throws IOException, InterruptedException {
            String line = value.toString();
            // Bỏ qua dòng tiêu đề
            if (line.startsWith("Name") || line.contains("WHO Region")) {
                return;
            }
            // Tách dòng theo ký tự tab (TSV)
            String[] fields = line.split("\t");
            if (fields.length < 3) {
                return;
            }
            String country = fields[0].trim();
            String region = fields[1].trim();
            String casesStr = fields[2].trim().replaceAll(",", ""); // Loại bỏ dấu phẩy nếu có

            try {
                int cases = (int) Double.parseDouble(casesStr);
                // Chỉ xử lý nếu WHO Region là "South-East Asia"
                if (region.equals("South-East Asia")) {
                    countryKey.set(country);
                    caseCount.set(cases);
                    context.write(countryKey, caseCount);
                }
            } catch (NumberFormatException e) {
                // Bỏ qua dòng nếu không chuyển đổi được số ca
            }
        }
    }

    public static class ASEANReducer extends Reducer<Text, IntWritable, Text, IntWritable> {
        private int globalSum = 0; // Tổng số ca của toàn bộ các quốc gia ASEAN

        @Override
        public void reduce(Text key, Iterable<IntWritable> values, Context context)
                throws IOException, InterruptedException {
            int sum = 0;
            for (IntWritable val : values) {
                sum += val.get();
            }
            globalSum += sum;
            context.write(key, new IntWritable(sum));
        }

        @Override
        protected void cleanup(Context context) throws IOException, InterruptedException {
            // Sau khi xử lý tất cả các key, xuất tổng số ca của toàn ASEAN
            context.write(new Text("Total ASEAN Cases:"), new IntWritable(globalSum));
        }
    }

    public static void main(String[] args) throws Exception {
        if (args.length != 2) {
            System.err.println("Usage: ASEANCaseCount <input path> <output path>");
            System.exit(-1);
        }

        Configuration conf = new Configuration();
        Job job = Job.getInstance(conf, "ASEAN Case Count");
        job.setJarByClass(ASEANCaseCount.class);
        job.setMapperClass(ASEANMapper.class);
        job.setReducerClass(ASEANReducer.class);
        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(IntWritable.class);
        
        // Dùng 1 reducer duy nhất để đảm bảo tổng toàn cục được tính chính xác
        job.setNumReduceTasks(1);

        FileInputFormat.addInputPath(job, new Path(args[0]));   // VD: /user/ktduong/lab03/input/WHO-COVID-19-20210601-213841.tsv
        FileOutputFormat.setOutputPath(job, new Path(args[1])); // VD: /user/ktduong/lab03/output-java

        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}




