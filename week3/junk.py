with open('week3/junk.txt', 'r') as file:
    #Read the content of the file
    content = file.readlines()

    #The length of the content in terms of number of lines
    con_len=[]
    for line in content:
        while line!='\n':
            con_len.append(line)
            break
    print(f'The length of the content in terms of number of line is {len(con_len)}')

    #Add a new line to the content
    content.append('text file nanalyssis\n')

    #Convert to lowercase
      
    for line in content:
          line=line.lower()
          print(line,end='')

    with open('week3/junk.txt', 'w') as file:
        for line in content:
            file.write(line.lower())
   



