import csv

with open('Bestseller - Sheet1.csv', 'r', newline="", encoding="utf-8") as file:
    reading = csv.reader(file)
    header = next(reading)  # Skip the header row and store it for later use
    sold_winner = None
    number_of_sold = 0
    for row in reading:
       sold = float(row[4])
       if sold > number_of_sold:
            number_of_sold = sold
            sold_winner = row
print(f'The most sold book is {sold_winner[0]}')
           
with open('Bestseller_info.csv', 'w', newline="", encoding="utf-8") as file: #be careful here with not using the same name archive, that way we avoid overwriting the original file and losing information. We create a new file with the information we want to keep.
    writing = csv.writer(file)
    writing.writerow(header) #this is the later use of the header that we stored before
    writing.writerow(sold_winner) #this is the most sold book that we found before

    


