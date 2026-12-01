from util import Input

inp = Input(2020, 2)
xs = inp.get_row_data()
count1 = 0
count2=0

for x in xs:
    row = x.split(' ')

    minima = int(row[0].split('-')[0])
    maxima = int(row[0].split('-')[1])

    letter = row[1][0]

    text = row[2]

    count_letter = 0
    for l in text:
        if l == letter:
            count_letter += 1
            if count_letter > maxima:
                break
        
    if (text[minima-1] == letter or text[maxima-1] == letter) and text[minima-1] != text[maxima-1]:
        count2 += 1
    
    if count_letter >= minima and count_letter <= maxima:
        count1+=1

print(count1)
print(count2)

