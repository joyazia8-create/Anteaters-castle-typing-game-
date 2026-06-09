import Main_game
import pygame

pygame.init()
Allow = False 
# Set the dimensions of the window
width = 800
height = 600
window_size = (width, height)

# Create the actual window
window = pygame.display.set_mode(window_size)

# Link background image
background_image = pygame.image.load('registeration/download.png')
background_image = pygame.transform.scale(background_image, window_size)

# create Button class. This class has three parameters: x (sets the x coordinate of the button),
# y (sets the y coordinate of the button), and image (links the button image).
class Button():
    def __init__(self, x, y, image, active=False ):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.active = True 
 # Display the button on the screen
    def draw(self):
        #if self.active:
          window.blit(self.image, self.rect)
 # Check whether the button is clicked or not
    def is_clicked(self, pos):
        # return self. active and self.rect.collidepoint(pos)   
        return self.rect.collidepoint(pos)
    def deactivate(self):
        self.active = False  
# Load button images, link, resize and create mute button 
mute_img = pygame.image.load('registeration/mute.png').convert_alpha()
# resize the image 
resize_mute_img = pygame.transform.scale(mute_img, (70, 70))
# create and set the dimension of the image in the screen.
mute_button = Button(10, 500, resize_mute_img)
# the same process for the exit button.
exit_image = pygame.image.load('registeration/exit.png').convert_alpha()
resize_exit_img = pygame.transform.scale(exit_image, (60, 60))
exit_button = Button(725, 0, resize_exit_img)
logo_image = pygame.image.load('registeration/logo_image.png').convert_alpha()
resize_logo_image = pygame.transform.scale(logo_image, (240, 210))
logo = Button(230, 50, resize_logo_image)
# same peocess for the login button
login_image = pygame.image.load('registeration/login.jpeg').convert_alpha()
resize_login_img = pygame.transform.scale(login_image, (250, 90))
login_button = Button(250, 250, resize_login_img)
#same process for the register image
register_image = pygame.image.load('registeration/register.jpeg').convert_alpha()
resize_register_img = pygame.transform.scale(register_image, (250, 90))
register_button = Button(250, 370, resize_register_img)
# same process for the back button.
back_image = pygame.image.load('registeration/back_image.png').convert_alpha()
resize_back_image = pygame.transform.scale(back_image, (80, 60))
back_button = Button(30, 0, resize_back_image)
# creating a submit button for registration process. This butoon will allow the users to sumit their name and their password. 
submit_image = pygame.image.load('registeration/Next.png').convert_alpha()
resize_submit_image= pygame.transform.scale(submit_image,(80,70))
submit_button = Button(560,120,resize_submit_image) 


# Set the initial screen value
current_screen = "main"# "main" for the main screen, "login" for the login screen

# Text input class
class TextInput:
   #set the dimensions of the text and the text area 
    def __init__(self, x, y, width, height ):
        self.rect = pygame.Rect(x, y, width, height)
      #set an empty text for the user
        self.text = ''
      #set the colour of the text 
        self.color = pygame.Color('red')
        self.active = False
      # set the amount of input character.
       # self.max_lenght= max_lenght

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:# Checks if a mouse button has been pressed.
            if self.rect.collidepoint(event.pos):
                self.active = not self.active
            else:
                self.active = False
            self.color = pygame.Color('red') if self.active else pygame.Color('red')
        if  event.type == pygame.KEYDOWN:#Checks if the mouse click occurred within the text input area.
            if self.active:
                if event.key == pygame.K_RETURN:
                #if the Enter key is pressed, it prints the entered text and resets
                    print(self.text)  # Print the entered text
                    self.text = ''
                elif event.key == pygame.K_BACKSPACE:
            #If the Backspace key is pressed, it removes the last character from the text.
                    self.text = self.text[:-1]
                else: 
                    if len(self.text)<20:# limit the amount of character less than 18.
                     self.text += event.unicode #For other keys, it adds the pressed character to the text.
    def draw(self, screen):
    # Render the text onto a surface with the specified color
      txt_surface = font.render(self.text, True, self.color)
    
    # set the width of the text surface with a minimum width of 200
      width = max(200, txt_surface.get_width() + 10)
    
    # Update the width of the button's rect to match the width of the text surface
      self.rect.w = width
    
    # Blit (draw) the text surface onto the screen at an offset of (5, 5) from the button's position
      screen.blit(txt_surface, (self.rect.x + 5, self.rect.y + 5))
    
    # Draw a rectangle around the button with the specified color and a border width of 2
      pygame.draw.rect(screen, self.color, self.rect, 2)
# Create text input fields for registration and login
input_box_username = TextInput(250, 80, 290, 50)
input_box_password = TextInput(250, 170, 290, 50)
class UserDatabase(): 
    def save_user_data(self):
        with open('user_data.test','w') as file:
            for name, password in zip(users_name_list,users_password_list):
                file.write(f'{name}:{password}\n')
    def load_user_data(self):
        try: 
          with open ('user_data.txt','r') as file :
            for line in file:
                name, password=line.strip().split(',')
                users_name_list.append(name)
                users_password_list.append(password)
        except FileExistsError:
            pass #File dosen't exist yet 

white =(255,255,255)
def display_message(message,duration):
    text = font.render(message, True, white)
    text_rect = text.get_rect(center=(width // 2, height // 2))
    window.blit(text, text_rect)
    pygame.display.update()
    pygame.time.delay(duration)
# Initialize font
font = pygame.font.Font(None, 36)
# initalize an empty array for the users input 
users_name_list =[]
users_password_list=[]
# Loop the game until running becomes False 
text_input=TextInput(25,80,290,50) 
#submited=False 

pygame.mixer.init()  
Music =pygame.mixer.Sound("registeration/Musics/actual_game.wav")
running = True
while running:
    mouse_pos=pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if exit_button.is_clicked(mouse_pos): 
                 running==False
            elif submit_button.is_clicked(mouse_pos): #and not submited: 
             #   submited = True
                if current_screen=="login":
                  if input_box_username.text in users_name_list and input_box_password.text in users_password_list: 
                       display_message("welcome")
                       Main_game.Actual_game().run()
                        #print("welcome")
                  else:  
                     display_message("incorect detials",5000)
                     
                #pygame.display.update()
                     # print("incorrect ditals")
                elif current_screen=="register":
                    users_name_list.append(input_box_username.text)
                    users_password_list.append (input_box_password.text) 
                    UserDatabase.save_user_data(users_name_list)
                    UserDatabase.save_user_data(users_password_list)
                    print("welcome")
                    Main_game.Actual_game ().run()
                pygame.display.update()                   
            elif mute_button.is_clicked(mouse_pos):
               # mute=True
                Music.stop()
              #  print("Mute button clicked!")
            elif login_button.is_clicked(mouse_pos):
                current_screen= "login"
            elif register_button.is_clicked(mouse_pos):
                current_screen = "register" 
                        
                login_button.deactivate() # Deactivate the login button while the users click on register button 
            elif back_button.is_clicked(mouse_pos):
                 current_screen = "main"
           

        input_box_username.handle_event(event)
        input_box_password.handle_event(event)
        text_input.handle_event(event)

    window.blit(background_image, (0, 0))
#def mainscreen():
    if current_screen == "main":
          mute_button.draw()
          exit_button.draw()
          login_button.draw()
          register_button.draw()
          back_button.draw()
          logo.draw()
#def login():
    elif current_screen == "login":
        register_button.active =False
        mute_button.draw()
        exit_button.draw()
        back_button.draw()
        submit_button.draw()
        text_username = font.render("Enter your user name:", True, (225,225, 225))
        text_password = font.render("Enter your password:", True, (225, 225, 225))
        text_rect_username = text_username.get_rect(center=(width // 2, height // 2 - 240))
        text_rect_password = text_password.get_rect(center=(width // 2, height //  2- 150))
      #  if submited == True: 
       #     if input_box_username.text in users_name_list and input_box_password.text in users_password_list: 
        #        print("welcome")
        #    else:
        #        print("incorrect ditals")
        window.blit(text_username, text_rect_username)
        window.blit(text_password, text_rect_password)
        pygame.draw.rect(window, (225, 225, 225), (250, 80, 290, 50))
        pygame.draw.rect(window, (225, 225, 225), (250, 170, 290, 50))
        input_box_username.draw(window)
        input_box_password.draw(window)
       # display_message("NOT YER")
#def register():
    elif current_screen == "register":
        mute_button.draw()
        exit_button.draw()
        back_button.draw()
        submit_button.draw()
        text_name = font.render("Enter your name:", True, (255, 255, 255))
        text_a_password = font.render("Enter a password:", True, (255, 255, 255))
        text_rect_name = text_name.get_rect(center=(width // 2, height // 2 - 240))
        text_rect_a_password = text_a_password.get_rect(center=(width // 2, height // 2 - 150))
       # if submit_button.is_clicked(mouse_pos):
        #    users_name_list.append(input_box_username.text)
         #   users_password_list.append (input_box_password.text) 
         #   UserDatabase.save_user_data(users_name_list)
         #   UserDatabase.save_user_data(users_password_list)
         #   print("welcome")    
        window.blit(text_name, text_rect_name)
        window.blit(text_a_password, text_rect_a_password)
        pygame.draw.rect(window, (255, 255, 255), (250, 80, 290, 50))
        pygame.draw.rect(window, (255, 255, 255), (250, 170, 290, 50))
        input_box_username.draw(window)
        input_box_password.draw(window)
        #if message is not None:
       # text.draw(window)
    pygame.display.update()
    Music.play()
pygame.quit()
 