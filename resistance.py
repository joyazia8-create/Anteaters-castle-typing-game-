# Import users and anteater class here 
import USER
import Anteater



class Gameresistance: #DefenseGameState changed =Gameresistance
    def __init__(self):
        ''' Initializes the GameState '''
        self._player = USER.Player()
        # zombies list implemented as queue -> first zombie in is first zombie
        # out when a zombie dies
        self._highestScore = 0 # initalise the highetst score to zero 
        self._currentScore = 0# intaitalise current score to zero 
        self.Anteater_SPeed = 0.005# seting up the spped of anteaters 
        self._Anteater_list= []# an empity list for anteaters 
        
        self._inputStr = "" # geting up the input string 
        
        
        self._life = 3 # set up the life of anteaters to 3 
        self._isAlive = True

        self._activateBolt = False
        
        self._shop = None


    def activateBolt(self): # function for activing the bolit 
        return self._activateBolt

    def reverseBolt(self): #function change the actving bolit 
        self._activateBolt = not self._activateBolt

    def player(self) -> USER.Player:
        # Return Player Class 
        return self._player
    def loadanteate(self) -> Anteater.ANTEATER:
        #Return anteaters 
        self._Anteater_list.append(Anteater.ANTEATER(self.Anteater_SPeed)) 
             
    def anteaterInvade(self):
        #Remove anteaters  if next anteaters in queue is at castle door coordinate
        if len(self._Anteater_list)> 0 and self._Anteater_list[0].top_left()[0] <= .09 and not self.activateBolt():
                             
            self._removeAnteater()
            self.decLife()

    def _removeAnteater(self):
        #Removes aanteater from anteater list a.k.a) anteater died
         #   queue style implementation
        self._inputStr = ""
        self._Anteater_list.remove(self._Anteater_list[0])

    def getAnteater(self) -> "list of anteaters":# getting the anteaters from the list.
        return self._Anteater_list 

    def check_character(self, charKey):
       # Checks the valid character in the anteaters[0] 
        if len(self._Anteater_list) > 0:
            needMatch = self._Anteater_list[0].getWordProblem() #chick wheather any anteater left. 
            if needMatch.checkIfSolved():

                if charKey == "return": #checks weather parameter equals to return 
                    self.reverseBolt()  # calling reveseBolt 
                    self._Anteater_list[0].reverseShocked() # the fist anteater and the reverseShocked function 
                    self._inputStr = "" # getting users input 
                else:
                    needMatch.makeSolZero() # make it equals to zero by challing the  makeSolZero function 
                    self._inputStr = "" # getting users inout 
                    self.changeAnteaterSpeed(0.000010)  # incremet the speed of anteater by 0.0000010 
            else:
                needMatch.inputChar(charKey) # chosing inout chatacter 
                self._inputStr += charKey # incremtet the users input by parameter 
                if needMatch.ZeroSolvedChar(): # checks wheater neeedMatch is equals to 0 
                    self._inputStr = "" # users inout 
                    self.changeAnteaterSpeed(0.000010) # speed increment 

    def changeAnteaterSpeed(self, speed): # responsable for chaning the spped of anteaters 
        for i in self._Anteater_list: # select the list of anteaters 
            i.changeSpeed(speed) # change speed 

    def checkEqualWord(self): #checks wheater any anteater left 
        if len(self._Anteater_list) > 0:      
            return self._inputStr == self._Anteater_list[0].getWordProblem().word()

    def gethighScore(self):
       # Return Highest Score
        return self._highestScore

    def getcurrentScore(self):
      #  Return Current Score 
        return self._currentScore

    def incScore(self):  # increase the score after any anteater dies               
        self._currentScore += len(self._Anteater_list[0].getWordProblem().word())

    def decLife(self): # dicrease the life of castle 
        self._life -= 1
        self._checkIfAlive()

    def life(self):
      #  Return player life left
        return self._life

    def isAlive(self):
      #  Return True if player is still alive
        return self._isAlive

    def _checkIfAlive(self):
       # Change isAlive to False if character has 0 life left
        if self._life == 0:
            self._isAlive = False

    def checkHighScore(self): # desplaing the highest score 
        if self._currentScore > self._highestScore:
            self._highestScore = self._currentScore

