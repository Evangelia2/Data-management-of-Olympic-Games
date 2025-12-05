CREATE TABLE EVENT(
    EName VARCHAR2(50) PRIMARY KEY,
    Sport VARCHAR2(50) NOT NULL,
    Type CHAR(5)
);

CREATE TABLE COUNTRY(
    NOC CHAR(5) PRIMARY KEY,
    Name VARCHAR2(50) NOT NULL
);

CREATE TABLE ATHLETE(
    AthleteID NUMBER PRIMARY KEY,
    Name VARCHAR2(50) NOT NULL,
    DateOfBirth DATE NOT NULL,
    Sex CHAR(5) NOT NULL,
    HasTeam CHAR(5),
    CONSTRAINT f_key_athlete_country FOREIGN KEY(HasTeam) REFERENCES COUNTRY(NOC)
);

CREATE TABLE GAMES(
    Year NUMBER(4),
    Period VARCHAR2(20),
    City VARCHAR2(20),
    HostedInCountry CHAR(5),
    PRIMARY KEY (Year, Period)
);

CREATE TABLE PARTICIPATION(
    Athlete NUMBER,
    Year Number(4),
    Period VARCHAR2(20),
    Event VARCHAR2(50),
    Medal VARCHAR2(20),
    CONSTRAINT p_keys_participation PRIMARY KEY (Athlete, Year, Period, Event),
    CONSTRAINT f_key_participation_athlete FOREIGN KEY(Athlete) REFERENCES ATHLETE(AthleteID),
    CONSTRAINT f_key_participation_event FOREIGN KEY(Event) REFERENCES EVENT(EName),
    FOREIGN KEY (Year, Period) REFERENCES GAMES (Year, Period)
);


