import csv

NUM_OF_ATTRIBUTES = 20
i = -1

query_athlete = ""
query_country = ""
query_event = ""
query_games = ""
query_participation = "INSERT INTO PARTICIPATION (Athlete, Year, Period, Event, Medal) VALUES\n"

tmp = []
query = ""

with open('datasets/athlete_events.csv', mode ='r')as file:
    csvFile = csv.reader(file)
    for lines in csvFile:
        i+=1
        if i==0: continue
        #if i > NUM_OF_ATTRIBUTES: break

        #participation = [lines[0], lines[9], lines[10], lines[12], lines[14]]
        #athlete = [lines[0], lines[1], lines[3], lines[2], lines[7]]
        #country = [lines[7], lines[6]]
        #games = [lines[9], lines[10], lines[11], lines[7]]
        #Also need type
        #event = [lines[12], lines[13]]

        ###### FETCH ALL UNIQUE EVENTS ######
        #if tmp.count(lines[13]) <= 0:
        #    query_event += "INSERT INTO EVENT VALUES ('%s', '%s', %s);\n" % (lines[13], lines[12], 'null')
        #    tmp.append(lines[13]) 

        ###### FETCH ALL UNIQUE GAMES ######
        #if tmp.count(lines[9]) <= 0:
        #    query_games += "INSERT INTO GAMES VALUES ('%s', '%s', '%s', '%s');\n" % (lines[9], lines[10], lines[11], lines[7])
        #    tmp.append(lines[9]) 

        ###### FETCH ALL UNIQUE ATHLETES ######
        #if tmp.count(lines[0]) <= 0:
        #    query_athlete += "INSERT INTO ATHLETE VALUES ('%s', '%s', '%s', '%s', '%s');\n" % (lines[0], lines[1], lines[3], lines[2], lines[7])
        #    tmp.append(lines[0]) 

        ###### PARTICIPATION TABLE ######
        query_participation += "INSERT INTO PARTICIPATION VALUES ('%s', '%s', '%s', '%s', '%s');\n" % (lines[0], lines[9], lines[10], lines[13], lines[14])

print(query_participation)

