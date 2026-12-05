// See https://aka.ms/new-console-template for more information

using System.Collections.Generic;

String line;
//Pass the file path and file name to the StreamReader constructor
StreamReader sr = new StreamReader("1.txt");
//Read the first line of text
line = sr.ReadLine();
//Continue to read until you reach end of file

Dictionary<string, int> dict = new Dictionary<string, int>();
while (line != null)
{
    //write the line to console window
    Console.WriteLine(line);
    if (dict.ContainsKey(line))
    {
        dict[line] += 1;
    }
    else
    {
        dict.Add(line, 1);
    }
    //Read the next line
    line = sr.ReadLine();
}
//close the file
sr.Close();
//Console.ReadLine();


var sortedDict = from entry in dict orderby entry.Value descending select entry;

int ret = Int32.Parse(sortedDict.ElementAt(0).Key) * Int32.Parse(sortedDict.ElementAt(1).Key) * Int32.Parse(sortedDict.ElementAt(2).Key);

Console.WriteLine(ret);

//part2


var sortedDict2 = from entry in dict orderby entry.Value ascending select entry;

int ret2 = Int32.Parse(sortedDict2.ElementAt(0).Key) * Int32.Parse(sortedDict2.ElementAt(1).Key) * Int32.Parse(sortedDict2.ElementAt(2).Key);

Console.WriteLine(ret2);
