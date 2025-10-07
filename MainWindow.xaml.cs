using System.Text;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Data;
using System.Windows.Documents;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using System.Windows.Navigation;
using System.Windows.Shapes;
using System.IO;

namespace PKPZlab4
{
    /// <summary>
    /// Interaction logic for MainWindow.xaml
    /// </summary>
    public partial class MainWindow : Window
    {
        public MainWindow()
        {
            InitializeComponent();
        }

        private void ProcessFile_Click(object sender, RoutedEventArgs e)
        {
            string inputFile = "InputData.txt";
            string outputFile = "OutputData.txt";

            if (!File.Exists(inputFile))
            {
                MessageBox.Show("InputData.txt not found!");
                return;
            }

            string[] lines = File.ReadAllLines(inputFile);
            int n = lines.Length;
            string[,] data = new string[n, 6];

            for (int i = 0; i < n; i++)
            {
                string[] parts = lines[i].Split(';');
                for (int j = 0; j < 6; j++)
                {
                    data[i, j] = parts[j];
                }
            }

            StringBuilder result = new StringBuilder();

            
            for (int i = 0; i < n; i++)
            {
                double tonnage = double.Parse(data[i, 3]); 
                if (tonnage > 2)
                {
                    result.AppendLine($"{data[i, 0]} ({data[i, 1]}) — {data[i, 2]}, {tonnage} т, {data[i, 4]} грн/т, {data[i, 5]} грн");
                }
            }
            ResultBox.Text = result.ToString();

            File.WriteAllText(outputFile, result.ToString());

            MessageBox.Show("Proccessing finished, results are saved in OutputData.txt");
        }
    }
}