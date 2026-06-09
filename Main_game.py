
import pygame 
import resistance #import resistace class
_FRAME_RATE = 10 # initalise frame rate
_INITIAL_WIDTH = 1024# initalise weidth 
_INITIAL_HEIGHT = 723# initalise height 

class Actual_game: #create the actul game class 
    def __init__(self):
        self._running = True # initalise running to True 
        self._state = resistance.Gameresistance() # calling Gameresistance class from resistant section 
        self._anteaterRemovalClock = 0 

        # current method of choosing anteater = mod by 2 where 0=big_anteater, 1=small_anteater
        self._nextanteater = 0 # initalise next anteater
        
        self.mainMenuEnable = True # initalise main menue 
        self.gameOver = False

        # Images
        #background image 
        self.game_background = pygame.image.load('registeration/images/Castle/Landscape3.jpg')
        #castle image 
        self.castle = pygame.image.load('registeration/images/Castle/castle23.png')
        #landscape background 
        self.main_background = pygame.image.load('registeration/images/Castle/main_background.png')
        #cloud image 
        self.the_Cloud = pygame.image.load('registeration/images/Castle/New_cloud.png')
        
        # the rectangle that the word is coming with anteater
        self.textBox = pygame.image.load('registeration/images/rectangle.png')
        #endgame image 
        self.endGameImg = pygame.image.load('registeration/images/end.webp')

# Big anteater images while walking 
        self.Big_anteater = [pygame.image.load('registeration/images/Castle/without.png'),\
                              pygame.image.load('registeration/images/Castle/without1.png')]
                          #    pygame.image.load('images/Castle/Zombi23.png'),\
                          #    pygame.image.load('images/Castle/Zombi24.png')]
# small anteater while walking 
        self.small_anteater = [
                    pygame.image.load('registeration/images/Castle/Zombi2.png'),\
                    pygame.image.load('registeration/images/Castle/Zombi21.png'),\
                    pygame.image.load('registeration/images/Castle/Zombi23.png'),\
                    pygame.image.load('registeration/images/Castle/Zombi24.png')]
        
# the hearts of castle (it inculde the lost heart as well as the complete hearts)
        self._heartImages = [pygame.image.load('registeration/images/Castle/oneheart.png'),\
                             pygame.image.load('registeration/images/Castle/two_hearts.png'),\
                             pygame.image.load('registeration/images/Castle/3hearts.png')]
        
        
        # resize the heart image 
        self._heartImages[0] = pygame.transform.scale(self._heartImages[0], (150, 27))
        self._heartImages[1] = pygame.transform.scale(self._heartImages[1], (150, 27))
        self._heartImages[2] = pygame.transform.scale(self._heartImages[2], (150, 27))
        
        
        #create init class
        # responsible for linking the anteater class with main_menue function.
        Anteater_Sprite = anteater_Movement()
        self.Anteater_Group = pygame.sprite.Group(Anteater_Sprite)
        
        # initialising the burn anteater imaegs for the small anteater 
        self.shocked_smallAnteater= [pygame.image.load('registeration/images/Burnt/Zombi2barn.png'),\
                                pygame.image.load('registeration/images/Burnt/Zombi21barn.png'),\
                                pygame.image.load('registeration/images/burnt/Zombi22barn.png'),\
                                pygame.image.load('registeration/images/burnt/Zombi21barn.png'),\
                                pygame.image.load('registeration/images/burnt/Zombi23barn.png')]
        # relocate the image 
        self.shocked_smallAnteater[0] = pygame.transform.scale(self.shocked_smallAnteater[0], (50, 60))
        self.shocked_smallAnteater[1] = pygame.transform.scale(self.shocked_smallAnteater[1], (50, 60))
        self.shocked_smallAnteater[2] = pygame.transform.scale(self.shocked_smallAnteater[2], (50, 60))
        self.shocked_smallAnteater[3] = pygame.transform.scale(self.shocked_smallAnteater[3], (50, 60))
        self.shocked_smallAnteater[4] = pygame.transform.scale(self.shocked_smallAnteater[3], (50, 60))
 # initialising the burn anteater imaegs for the big anteater 
        self.shocked_bigAnteater= [pygame.image.load('registeration/images/Burnt/without1burn1.png'),\
                                pygame.image.load('registeration/images/Burnt/without1burn2.png'),\
                                pygame.image.load('registeration/images/Burnt/without1burn1.png'),\
                                pygame.image.load('registeration/images/Burnt/without1burn3.png'),\
                                pygame.image.load('registeration/images/Burnt/without1burn4.png')]
        # relocate the image
        self.shocked_bigAnteater[0] = pygame.transform.scale(self.shocked_bigAnteater[0], (50, 60))
        self.shocked_bigAnteater[1] = pygame.transform.scale(self.shocked_bigAnteater[1], (50, 60))
        self.shocked_bigAnteater[2] = pygame.transform.scale(self.shocked_bigAnteater[2], (50, 60))
        self.shocked_bigAnteater[3] = pygame.transform.scale(self.shocked_bigAnteater[3], (50, 60))
        self.shocked_bigAnteater[4] = pygame.transform.scale(self.shocked_bigAnteater[3], (50, 60))        

        #built-in function for music on Pygame 
        pygame.mixer.init()
        #initialising the menu music 
        self.menuMusic = pygame.mixer.Sound("registeration/Musics/actual_game.wav")
        #initialising the actual game music
        self.gameplayMusic = pygame.mixer.Sound("registeration/Musics/Menue.wav")
      
    #function responsible for running the game 
    def run(self) :
        pygame.init()
    # function returns a new clock object that 
    # can be used to control the frame rate of the game.
        try:
            clock = pygame.time.Clock()
            self._create_surface((_INITIAL_WIDTH, _INITIAL_HEIGHT))
#change only in  anteaterColor 
            count = 0
            #condation if the game runs 
            while self._running:
                #crateing the form 
                clock.tick(_FRAME_RATE)
                if not self.mainMenuEnable:
                    # if count didved by 35 and == to zero:
                    if count % 35 == 0:
                        #it will load another anteater by calling the 
                        #function loadanteate from the resistance class 
                        self._state.loadanteate()
                        # it will decrement the anteater by one 
                        self._state._Anteater_list[-1].anteaterColor = self._nextanteater % 2
                        # increment the next anteater    
                        self._nextanteater += 1
                    #calling anteaterInvade funtion from resistance class 
                    self._state.anteaterInvade()
                #checks whether the castle has heart left 
                if self._state.isAlive():
                    # it will inable users to spell the words 
                    self._handle_events()
                    # # will draw the castle 
                    self._draw_Castle()
                    # increment the count by one 
                    count += 1
            
                else:
                    self._state.checkHighScore()
                    self._handle_events()
                    self.gameplayMusic.stop()
                    self.endGame()

        finally:
            pygame.quit()
            
    #responsible for any event(any behaviour in the game)
    def _handle_events(self):
        # bulit-in function for checking any event 
        for event in pygame.event.get():
            #calling handle event function 
            self._handle_event(event)

    # responsible for any event in the game specially  inputs 
    def _handle_event(self, event) :
        #This condition checks if the type of the event is a quit event
        if event.type == pygame.QUIT:
            # running will stop 
            self._running = False
        #checks if the type of a particular event is a video resize event
        elif event.type == pygame.VIDEORESIZE:
            # ifits video resize it will create the surface 
            self._create_surface(event.size)
            #representing the event type for a key press
        elif event.type == pygame.KEYDOWN:
            # evaluates to true when the key press event 
            # is specifically for the spacebar
            if event.key == pygame.K_SPACE:
                #if space pressed:
                if self.mainMenuEnable:
                    #the main menue will became false 
                   self.mainMenuEnable = False
                   #is alive function false 
                if not self._state.isAlive():
                    # isAlive function became true from the resistance class 
                    self._state._isAlive = True
                    # the amount of life will be 3 
                    self._state._life = 3
                    # calling the list of anteaters from the resistance class 
                    self._state._Anteater_list = []
                    # increase the speed of anteater 
                    self._state.Anteater_SPeed = 0.005 
                    #initialise current score to 0 
                    self._state._currentScore = 0
            else:
                #returns a string representing the name of the key.
                stringKey = pygame.key.name(event.key)
                #calling the check_character function from the resistance class 
                self._state.check_character(stringKey)

            if event.key == pygame.K_ESCAPE:
                self._running = False
                # close the music                 
                self.menuMusic.stop()
                self.gameplayMusic.stop()
    

   # function is responsable for creating the surface 
    def _create_surface(self, size: (int, int)): 
        # built in function which is making the size 
        self._surface = pygame.display.set_mode(size)
        # resising not implemented completely setting the pixel of width and height 
        bg_x = self._frac_x_to_pixel_x(1024 / self._surface.get_width())
        bg_y = self._frac_y_to_pixel_y(750 / self._surface.get_height())
        # calling the landscape picture 
        self.game_background = pygame.transform.scale(self.game_background,(bg_x, bg_y))
        # coation of castle coordinate  for x 
        castle_x = 300 / self._surface.get_width()
        #coation of castle coordinate  for y 
        castle_y = 400 / self._surface.get_height()
        x = self._frac_x_to_pixel_x(castle_x)
        y = self._frac_y_to_pixel_y(castle_y)
        #built in function to set the castle 
        self.castle = pygame.transform.scale(self.castle, (x, y)) 

# creating the function for castle 
    def _draw_Castle (self) :
        #The condation if manin menu runs (initalised at the start of the class)
        if self.mainMenuEnable:   
            # it will paly the menu msic 
            self.menuMusic.play(-1)
    # calling the mainMenu function to display the background 
            self._draw_mainMenu()

        else: # creating the background  
           # it will play the  actual game music        
            self.gameplayMusic.play(-1) 
            # the menu music will be stoped        
            self.menuMusic.stop()
            self._surface.blit(self.game_background,(0,0))
            # relocate the castle 
            self._surface.blit(self.castle,(0,255))                                             ###
            self._draw_anteaters()###  
            self._draw_currentScore()
            # draw the cloud 
            self._draw_cloud()
            #build in function(responsable for displaying the whole thing)
            pygame.display.flip()
            
            #check whether the bolt haven't drawn before 
            if self._state.activateBolt():
                # calling the bolt function 
                self._draw_bolt()
                # increment _anteaterRemovalClock by one 
                self._anteaterRemovalClock += 1
                # check if there are two anteater killed 
                if self._anteaterRemovalClock == 2:
                    #checks if the list of anteates  is not empty 
                   if self._state._Anteater_list != []:
                         #calling the incScore from the resistance class 
                        self._state.incScore()
                        #remove one anteater from the lift of anteaters on the resistance class 
                        self._state._Anteater_list.remove(self._state._Anteater_list[0]) 
                        #increase the speed of the next anteater 
                        self._state.Anteater_SPeed += 0.00165 
                        #calling reversBolt function to set the value of bolt to True 
                        self._state.reverseBolt() 
                        self._anteaterRemovalClock = 0
             
            #calling the cloud  function 
            self._draw_cloud()
            #calling the heart function
            self._draw_hearts()
            # bulit-in function from pygame 
            pygame.display.flip()
# responsable for creating anteater on the screen 
    def _draw_anteaters(self):
        #looping trough get anteater function form resistance class 
        for z in self._state.getAnteater():
            # pass the loop in the other function 
            self._draw_anteater(z)

# responsible for dawing the anteater 
    def _draw_anteater(self, z) :
        #initalising the x and y coordinates of anteater 
        anteater_x,anteater_y =  z.top_left()
        widthFrac = z.getWidth()# initalise width 
        heightFrac = z.getHeight()# initalise height 
        top_left_pixel_x = self._frac_x_to_pixel_x(anteater_x) # change the x coordinate into pixel 
        top_left_pixel_y = self._frac_y_to_pixel_y(anteater_y)#change the x coordinate into pixel  
        width_pixel = self._frac_x_to_pixel_x(widthFrac) # width in pixel 
        height_pixel = self._frac_y_to_pixel_y(heightFrac) # height in pixel 
        #built -in function resposabile for locating the height and width 
        anteaterRectangle = pygame.Rect(top_left_pixel_x, top_left_pixel_y, width_pixel, height_pixel)
        
        #calling anteatercoloer varible form the resistance class 
        if z.anteaterColor ==0:  
            # checks if the anteater has been shocked.   
            if z.isShocked(): 
                # display the shocked anteater images 
             anteaterImage  = self.shocked_smallAnteater[z.chooseShockedIndex()]    
            else:    
                 #initaling the small anteater image 
             anteaterImage  = self.small_anteater[z.chooseImageIndex(self.small_anteater)]
        else:  
            if z.isShocked():
                 anteaterImage  = self.shocked_bigAnteater[z.chooseShockedIndex()]    
            else:
        #initaling the big anteater image 
             anteaterImage  = self.Big_anteater[z.chooseImageIndex(self.Big_anteater)]

        # creating the image in the game 
        sendImage = pygame.transform.scale(anteaterImage ,(width_pixel, height_pixel))
       #update the anteater 
        z.update()                                                                                              ### self._draw_text(z,top_left_pixel_x,top_left_pixel_y)
        #built the anteater image 
        self._draw_text(z,top_left_pixel_x,top_left_pixel_y)
        self._surface.blit(sendImage, anteaterRectangle)

   #responsible for displaying the current score on screen 
    def _draw_currentScore(self):
        # the font That current score shoud be shown  
        basicfont = pygame.font.Font("registeration/fonts/Current.ttf", 25)
        # name of the word to be displayed 
        word = "Current Score: "                                                     + str(self._state.getcurrentScore())
        # creating the text 
        text = basicfont.render(word, True, (0, 0, 0))
        #built in function 
        textrect = text.get_rect()
        textrect.centerx = 140
        textrect.centery = 20
        # built the code 
        self._surface.blit(text, textrect)
        
    #responsible for displaing the heart in the screen 
    def _draw_hearts(self) :
       # calling the _life varible from the resistance part 
       heart = self._state._life
       #build the heart
       self._surface.blit(self._heartImages[heart-1], (108, 195))                

    # function responsible for maling thunder 
    def _draw_bolt(self) :
        # checks if any anteater left by calling getAnteater function from the resistance class 
        if len(self._state.getAnteater()) > 0:
            # draw the thunder from the center of the cloud 
            cloud_center = (555, 120)
            # finding the location of anteater by calling the function get anteater
            anteater_location = self._state.getAnteater()[0].top_left()
           # finding the x coordinate of anteater by passing the anteater_location to
           # _frac_x_to_pixel_x function 
            Anteater_x = self._frac_x_to_pixel_x(anteater_location[0]) + 1
            
            # finding the y coordinate of anteater by passing the anteater_location to
           # _frac_y_to_pixel_y function 
            Anteater_y = self._frac_y_to_pixel_y(anteater_location[1]) 
            
          #dreaw the thunder by bulit-in function line 
            pygame.draw.line(self._surface, (237,192,7), cloud_center, (Anteater_x, Anteater_y), 25)

    def _frac_x_to_pixel_x(self, frac_x: float):
        #Convert Fractional Coordinate of X to Pixel X Coordinate 
        return self._frac_to_pixel(frac_x, self._surface.get_width())

    def _frac_y_to_pixel_y(self, frac_y: float) :
        # Convert Fractional Coordinate of Y to Pixel Y Coordinate 
        return self._frac_to_pixel(frac_y, self._surface.get_height())

    def _frac_to_pixel(self, frac: float, max_pixel: int):
        return int(frac*max_pixel)

    def _draw_mainMenu(self): 
        # this function is responsable for displaying the main menue.
        self.main_background = pygame.transform.scale(self.main_background,(1024,723))
        #initaling the background width and height
        self._surface.blit(self.main_background,(0,0))
        #calling anteater's movement class 
        self.Anteater_Group.update()
        self.Anteater_Group.draw(self._surface)
        # responsable for entire display 
        pygame.display.flip()

#function responsabile for makeing the task at the top of the anteaters 
    def _draw_text(self,z,x,y):
        #calling the rectangle image 
        self.textBox = pygame.transform.scale(self.textBox, (170, 50))
        # initalise the font of the word 
        basicfont = pygame.font.Font("registeration/fonts/Keyboard.ttf", 25)
        # for each anteater choose a word for the getwordProblem class 
        word = z.getWordProblem().word()
        # initalise the location of the text 
        text = basicfont.render(word, True, (0, 0, 0), (255,255,255)) 
        #Built the surface of the the tringle
        textrect = text.get_rect() 
    
        # X centre coordinate 
        textrect.centerx = x + 55
        # Y centre coodinate 
        textrect.centery = y - 30
        
        #The location of the rectangle
        self._surface.blit(self.textBox, (x - 30, y - 55))
        #bulit the word
        self._surface.blit(text, textrect)
 
    # this function is respondsable for displaying the cloud 
    def _draw_cloud(self):
        # importing the cloud image in the background 
        self.the_Cloud = pygame.transform.scale(self.the_Cloud, (310, 120))
        # the input taking font 
        basicfont = pygame.font.Font("registeration/fonts/Keyboard.ttf", 35)
        # importing inputStr varible from resistance class 
        word = self._state._inputStr
        # locate where the text should be taken 
        text = basicfont.render(word, True, (255, 255, 255))
        # checks whether the typed word matches the given word 
        if  self._state.checkEqualWord():
            # if matches it will change the font colour 
            text = basicfont.render(word, True, (128, 255, 28))
            
        textrect = text.get_rect()# build-in function(return a pygame rect of the image)
        textrect.centerx = self._surface.get_rect().centerx + 30 #relcate the clound 
        textrect.centery = 150
        
        #built the cloud 
        self._surface.blit(self.the_Cloud, (400,60))
        #built the text 
        self._surface.blit(text, textrect)

    #function responsible for displaying the highest score 
    def _displayHighestScore(self):
        # font of displying the highest score 
        basicfont = pygame.font.Font("registeration/fonts/Keyboard.ttf", 25)
        # calling the hethighSocre form the resistance class 
        word_high = "Highest Score: "+ str(self._state.gethighScore())
        # getting the current score by calling the getcurrenscore function 
        word_current = "Current Score: "+ str(self._state.getcurrentScore()) 
        #creating the task for highest score 
        high = basicfont.render(word_high, True, (0, 0, 0))
        # creating the task for current score 
        current = basicfont.render(word_current, True, (0, 0, 0))
        #calling the get_rect function for highest score 
        highrect = high.get_rect()
       #calling the get_rect function for current score  
        currentrect = current.get_rect()
        #initialised the current and high score 
        highrect.centerx = 500
        highrect.centery = 50
        currentrect.centerx = 500
        currentrect.centery = 100
        # build the surface for these scores 
        self._surface.blit(high, highrect)
        self._surface.blit(current, currentrect)
        
# founction responsible for displying the end game images 
    def endGame(self):
        # the end game image
        self.endGameImg = pygame.transform.scale(self.endGameImg,(1024,768))
        #bild the surface 
        self._surface.blit(self.endGameImg,(0,0))
        # calling the highestScore function 
        self._displayHighestScore()
        #self.message = print("Press the space to start")
        pygame.display.flip()

#class is responsible for anteater movement. 
class anteater_Movement(pygame.sprite.Sprite):
    def __init__(self):
        super(anteater_Movement, self).__init__()
        self.images = [] # an array to contain the anteater's image 
        # anteaters walking images. 
        self.images.append(pygame.image.load('registeration/images/Castle/Zombi2.png'))
        self.images.append(pygame.image.load('registeration/images/Castle/Zombi21.png'))
        self.images.append(pygame.image.load('registeration/images/Castle/Zombi23.png'))
        self.images.append(pygame.image.load('registeration/images/Castle/Zombi24.png'))
        self.index = 0
        self.image = self.images[self.index]
        # locating anteater 
        self.rect = pygame.Rect(700, 500, 50, 50)

    #responsabele of updating the anteaters' walking images
    def update(self):
        self.index += 1 # increment the index by one 
        if self.index >= len(self.images):
            self.index = 0#

        self.image = self.images[self.index]
        # resize the size of anteater 
        self.image = pygame.transform.scale(self.image,(200,200))

if __name__ == '__main__':
  Actual_game().run()
