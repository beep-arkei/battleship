length, width, shipCount = askInputs(players)
    
    playingField = Field(length, width, players)
    playerA = Player(players[0], shipCount, Side.LEFT.name, True)
    playerB = Player(players[1], shipCount, Side.RIGHT.name, True)
