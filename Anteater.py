import pygame # importing from pygame 
import WordProblem# importing from wordproblem 

_ANTEATER_WIDTH = 0.080 # intalise anteater width 
_ANTEATER_HEIGHT = 0.080 # initalise anteater height 
class ANTEATER(pygame.sprite.Sprite): # the parameter,in the case, is pygame.sprite.Sprite 
    #which anteater inherates atterbiutes and methos from. 
    def __init__(self, speed):  
        super(ANTEATER, self).__init__()
        self._width = _ANTEATER_WIDTH # initalise width 
        self._height = _ANTEATER_HEIGHT# intialise height 
        self._speed = speed # anteater speed 
        self.top_left_x = 1 - self._width / 2 # initalise x coordienate 
        self.top_left_y = 0.82 - self._height / 2 # intialise y coordientate 

        self.anteaterColor = 0 # anteater colour to 0 
        self._isShocked = False# anteater is shocked  false 
        self._shockedIndex = 0
        #initalising the location and getting word from the word problem class.
        self._word = WordProblem.WordProblem(self.top_left_x, self.top_left_y) 

        self.index = 0

    def shockedIndex(self):
        return self._shockedIndex
        # return shocked index 
    def chooseShockedIndex(self):
        # return shockedindex and increnmet the value by1 
        index = self._shockedIndex % 5
        self._shockedIndex += 1
        return index

    def isShocked(self):
        return self._isShocked

    def reverseShocked(self):
        #return if anteater shocked 
        self._isShocked = not self._isShocked

    def update(self):
        ## Barrier For Now
        self.move_left()

    def chooseImageIndex(self, Images: 'List of anteater'):
        #chose the list of anteaters image in this function 
        self.index += 1 # increment index by 1 
        if self.index == len(Images): # if index equals to the number of anteater image than 
            self.index = 0 #  the  numebr of index will set to zero 
        return self.index # retun index 

    #def chooseImageIndex2(self, Images: 'List of anteater'):
    #    self.index += 1
    #    if self.index == len(Images):
    #        self.index = 0
    #    return self.index


    def top_left(self) -> (float, float):
      #  Return Position of the anteater in a tuple '''
        return (self.top_left_x, self.top_left_y)

    def getWidth(self) -> float:
        # Get Width 
        return self._width

    def getHeight(self) -> float:
        # Get Height 
        return self._height
    
    def getWord(self) -> str:
        # Get Word 
        return self._word

    def move_left(self) -> None:
         #anteater Move to Left 
        self._move(-self._speed)
        
    def changeSpeed(self,newSpeed):
       #  Change Speed 
        self._speed += newSpeed

##    def changeWord(self, newWord):
##        ''' Change Word '''
##        self._word = newWord
        
    def _move(self, delta_x: float) -> None:
        # anteater Move (Private Function)
        tl_x = self.top_left_x
        new_x = tl_x + delta_x
        self.top_left_x = new_x

    def getWordProblem(self) -> WordProblem.WordProblem:
        return self._word
        


