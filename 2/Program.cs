using System.ComponentModel;

List<char> path = new List<char>{'o', 'y', 'g', 'b', 'v', 'r'};


string rearanged = "";

String line2;
//Pass the file path and file name to the StreamReader constructor
StreamReader sr2 = new StreamReader("2.txt");
//Read the first line of text
line2 = sr2.ReadLine();

for (int i = 5; i >= 0; i--)
{
    for (int j = 0; j < line2.Length; j++)
    {
        if (line2[j] == path[i])
        {
            rearanged += path[i];
        }
    }
}

//Console.WriteLine(rearanged);


int res = 1;
int cur_idx = 0;
char cur_char = 'r';

while (line2 != null)
{
    //write the line to console window
    //Console.WriteLine(line);

    for (int i = 0; i < rearanged.Length; i++)
    {
        if (cur_char == rearanged[i])
        {
            res += 6;
        }
        else
        {
            bool found = false;
            int count = 0;
            while (!found)
            {
                char tmp = path[cur_idx % 6];
                if (tmp == rearanged[i])
                {
                    found = true;
                    res += count;
                    cur_char = tmp;
                }
                else
                {
                    cur_idx += 1;
                }

                count += 1;
            }
        }
    }
    //Read the next line
    line2 = sr2.ReadLine();
}


sr2.Close();


Console.WriteLine(res);
