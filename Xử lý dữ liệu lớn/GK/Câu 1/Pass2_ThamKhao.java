import java.io.IOException;
import java.util.ArrayList;
import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.mapreduce.Mapper;
import org.apache.hadoop.mapreduce.Reducer;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

public class APriori {	
    public static class ApriorMapper extends Mapper<Object, Text, Text, Text> { 
        private Text outputKey = new Text();
        private Text outputValue = new Text();

        @Override
        protected void map(Object key, Text value, Context context) throws IOException, InterruptedException {
            String line = value.toString();
            String[] parts = line.split(",");
            String memberNumber = parts[0];
            String date = parts[1];
            String itemDescription = parts[2];

            outputValue.set(itemDescription);
            outputKey.set(memberNumber + "," + date);
            context.write(outputKey, outputValue);
        }
    }

    public static class APrioriReducer extends Reducer<Text, Text, Text, IntWritable> { 
        private IntWritable result = new IntWritable();
        private IntWritable one = new IntWritable(1);
        private Text pair = new Text();

        @Override
        protected void reduce(Text key, Iterable<Text> values, Context context) throws IOException, InterruptedException {
            ArrayList<String> items = new ArrayList<>(); 

            for (Text val : values) {
                items.add(val.toString());
            }

            for (int i = 0; i < items.size(); i++) {
                for (int j = i + 1; j < items.size(); j++) {
                    String itemPair = items.get(i) + "," + items.get(j);
                    pair.set(itemPair);
                    context.write(pair, one);
                }
            }
        }
    }

    public static void main(String[] args) throws Exception {
        Configuration conf = new Configuration();
        Job job = Job.getInstance(conf, "A-Priori Algorithm");
        job.setJarByClass(APriori.class);
        job.setMapperClass(ApriorMapper.class);
        job.setReducerClass(APrioriReducer.class);
        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(Text.class); 
        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));
        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}

