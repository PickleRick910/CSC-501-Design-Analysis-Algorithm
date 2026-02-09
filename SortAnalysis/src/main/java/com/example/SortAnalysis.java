package com.example;

import java.util.Random;
import org.jfree.chart.ChartFactory;
import org.jfree.chart.ChartPanel;
import org.jfree.chart.JFreeChart;
import org.jfree.chart.plot.PlotOrientation;
import org.jfree.data.xy.XYSeries;
import org.jfree.data.xy.XYSeriesCollection;
import org.jfree.ui.ApplicationFrame;
import org.jfree.ui.RefineryUtilities;

public class SortAnalysis extends ApplicationFrame {

    public SortAnalysis(String title) {
        super(title);
    }

    public static int sortAndCount(int[] A) {
        int count = 0;
        int n = A.length;
        for (int i = 1; i < n; i++) {
            int v = A[i];
            int j = i - 1;
            while (j >= 0 && A[j] > v) {
                count++;
                A[j + 1] = A[j];
                j--;
            }
            if (j >= 0) {
                count++; // Counting the comparison when A[j] <= v
            }
            A[j + 1] = v;
        }
        return count;
    }

    public static void main(String[] args) {
        int[] sizes = {1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000, 5500, 6000, 6500, 7000, 7500, 8000, 8500, 9000, 9500};
        Random rand = new Random();

        XYSeries comparisonSeries = new XYSeries("Number of Comparisons");
        XYSeries timeSeries = new XYSeries("Running Time (ms)");

        for (int size : sizes) {
            int totalComparisons = 0;
            long totalTime = 0;
            for (int run = 0; run < 20; run++) {
                int[] array = new int[size];
                for (int i = 0; i < size; i++) {
                    array[i] = rand.nextInt(size);
                }
                long startTime = System.currentTimeMillis();
                totalComparisons += sortAndCount(array);
                long endTime = System.currentTimeMillis();
                totalTime += (endTime - startTime);
            }
            double averageComparisons = totalComparisons / 20.0;
            double averageTime = totalTime / 20.0;

            comparisonSeries.add(size, averageComparisons);
            timeSeries.add(size, averageTime);

            System.out.println("Array Size: " + size + ", Average Comparisons: " + averageComparisons + ", Average Time (ms): " + averageTime);
        }

        plotData("Number of Comparisons vs Array Size", "Array Size", "Number of Comparisons", comparisonSeries);
        plotData("Running Time (ms) vs Array Size", "Array Size", "Running Time (ms)", timeSeries);

        // Estimate for size 10,000
        int[] array10000 = new int[10000];
        for (int i = 0; i < 10000; i++) {
            array10000[i] = rand.nextInt(10000);
        }
        long startTime10000 = System.currentTimeMillis();
        int comparisons10000 = sortAndCount(array10000);
        long endTime10000 = System.currentTimeMillis();
        long time10000 = endTime10000 - startTime10000;

        System.out.println("Estimated Comparisons for Array Size 10,000: " + comparisons10000);
        System.out.println("Estimated Running Time for Array Size 10,000: " + time10000 + " ms");
    }

    private static void plotData(String title, String xAxisLabel, String yAxisLabel, XYSeries series) {
        XYSeriesCollection dataset = new XYSeriesCollection(series);
        JFreeChart chart = ChartFactory.createScatterPlot(
                title,
                xAxisLabel,
                yAxisLabel,
                dataset,
                PlotOrientation.VERTICAL,
                true,
                true,
                false
        );

        ApplicationFrame frame = new ApplicationFrame(title);
        ChartPanel chartPanel = new ChartPanel(chart);
        chartPanel.setPreferredSize(new java.awt.Dimension(800, 600));
        frame.setContentPane(chartPanel);
        frame.pack();
        RefineryUtilities.centerFrameOnScreen(frame);
        frame.setVisible(true);
    }
}


