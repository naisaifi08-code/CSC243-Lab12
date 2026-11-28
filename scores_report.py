with open("scores.txt", "w") as file:
    file.write("Maya,78\n")
    file.write("Karim,55\n")
    file.write("Nour,91\n")
    file.write("Jad,60\n")
    file.write("Sara,ok\n")
try:
    with open("scores.txt", "r") as file:
        count = 0
        karim_score = 0
        records = []
        
        for line in file:
            data = line.strip().split(",")
            
            if len(data) != 2:
                continue
            
            name = data[0]
            score = data[1]
            
            if score.isdigit():
                score = int(score)
                count += 1
                records.append([name, score])
                
                if name == "Karim":
                    karim_score = score
        print(karim_score)
        print(count)
        
    for record in records:
        if record[0] == "Maya":
            record[1] = 88
            
    new_records = []
    
    for record in records:
        if record[0] != "Nour":
            new_records.append(record)
            
    with open("scores.txt", "w") as file:
        for record in records:
            file.write(record[0] + "," + str(record[1]) + "\n")
            
    with open("pass.txt", "w") as file:
        for record in new_records:
            if record[1] >= 60:
                file.write(record[0] + "\n")
                print(record[0])

        
except FileNotFoundError:
    print("File not found")
    