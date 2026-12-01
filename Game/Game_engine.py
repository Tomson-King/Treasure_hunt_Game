import pygame
from sys import exit
from .Display import * 
import json
MAP=None

with open("./Game/Dungeons.json","r") as f:
            DUNGEON=json.load(f)
def change_map(opt):
    global MAP

    match(opt):
        case 0:
            with open("./Game/sea_and_islands.json","r") as f:
                MAP=json.load(f)
        case 1:
            with open("./Game/dungeon_map_1.json","r") as f:
                MAP=json.load(f)
        case 2:
            with open("./Game/dungeon_map_2.json","r") as f:
                MAP=json.load(f)
        case 3:
            with open("./Game/dungeon_map_3.json","r") as f:
                MAP=json.load(f)
        
class Player():
    # major atributes
    # player (x,y)
    
    def __init__(self,coords):
        change_map(0)     
        with open("./Game/game_attributes.json","r") as f:
            gameatts=json.load(f)
        self.ingame=True
        self.screen_x=gameatts["screen"]["width"]
        self.screen_y=gameatts["screen"]["height"]
        self.image=pygame.Surface((50,50))
        self.image.fill("red")
        self.rect=self.image.get_rect()
        self.rect.midbottom=(self.screen_x//2,self.screen_y//2)
        self.x=coords[0]
        self.y=coords[1]
        self.pos=(int(self.x),int(self.y)) 
        self.Dungeon=False
        self.key={'w': True,'s': True,'a': True,'d': True}
        self.delta=20
        self.grid=100
        self.sprite=[(self.image,self.rect)]
        self.map=0
    def movement(self):
        key=pygame.key.get_pressed()
        self.player_collision()
        if key[pygame.K_w]:
            self.player_collision()
            #if self.key['w']: self.y+=self.delta
            self.y+=self.delta
            if not self.key['w']: self.image.fill("blue")
            else:
                self.image.fill("red")
            
        if key[pygame.K_s]:
            self.player_collision()
            #if self.key['s']: self.y-=self.delta
            self.y-=self.delta
            if not self.key['s']: self.image.fill("blue")
            else:
                self.image.fill("red")
            
        if key[pygame.K_a]:
            self.player_collision()
            #if self.key['a']: self.x+=self.delta
            self.x+=self.delta
            if not self.key['a']: self.image.fill("blue")
            else:
                self.image.fill("red")
            
        if key[pygame.K_d]:
            self.player_collision()
            #if self.key['d']: self.x-=self.delta
            self.x-=self.delta
            if not self.key['d']: self.image.fill("blue")
            else:
                self.image.fill("red")
        if key[pygame.K_SPACE]:
            if self.Dungeon:
                self.ingame=False
                self.map=DUNGEON[str((int((((0-self.pos[0])-self.grid/2)//self.grid)+1),int((((0+self.pos[1])-self.grid/2)//self.grid)+1)))]
            

        if(self.Dungeon):self.image.fill("yellow")
        self.pos=(int(self.x),int(self.y))  
        with open("./Game/game_attributes.json","r") as f:
            gameatts=json.load(f) 
        gameatts["player"]["x"],gameatts["player"]["y"]=int(self.x),int(self.y)
    
        self.screen_x=gameatts["screen"]["width"]
        self.screen_y=gameatts["screen"]["height"] 
        self.rect.midbottom=(self.screen_x//2,self.screen_y//2)
        with open("./Game/game_attributes.json","w") as f:
            json.dump(gameatts,f,indent=4)
    def player_collision(self):
        obstacle=Map(self,(0,0))
        Obstacles=obstacle.create_Obstacles(self)
        Dungeons=obstacle.create_Dungeons(self)
        self.key={'w': True,'s': True,'a': True,'d': True}
        self.Dungeon = False
        pos=self.rect.midbottom
        
        for i in Obstacles:
            if i.collidepoint(pos[0],pos[1]+self.delta):
                self.key['s']=False
            if i.collidepoint(pos[0],pos[1]-self.delta):
                self.key['w']=False
            if i.collidepoint(pos[0]+self.delta,pos[1]):
                self.key['d']=False
            if i.collidepoint(pos[0]-self.delta,pos[1]):
                self.key['a']=False
        for j in Dungeons:
            if j.collidepoint(pos[0],pos[1]):
                self.Dungeon=True
            

    def get_coord_display(
        self,
        font=None,
        font_size=16,
        text_color=(245, 247, 250),
        bg_color=(24, 28, 36, 210),
        border_color=(80, 220, 140),):

        """Return (img, rect) for displaying the given (x, y) coordinates."""
        coords=(int((((0-self.pos[0])-self.grid/2)//self.grid)+1),int((((0+self.pos[1])-self.grid/2)//self.grid)+1))
        ix, iy = round(coords[0]), round(coords[1])
        active_font = pygame.font.Font(font, font_size)

        label = active_font.render(f"coords:({ix}, {iy})", True, text_color)
        pad_x, pad_y = 8, 4
        w = label.get_width() + pad_x * 2
        h = label.get_height() + pad_y * 2

        img = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(img, bg_color, (0, 0, w, h), border_radius=5)
        pygame.draw.rect(img, border_color, (0, 0, w, h), width=1, border_radius=5)
        img.blit(label, (pad_x, pad_y))

        rect = img.get_rect(topleft=(100,100))
        self.coords = [(img, rect)]
    def update(self):
        self.movement()
        self.get_coord_display()
        self.sprite=[(self.image,self.rect)]
class Map():
    # should update based on player coords
    
    
    def __init__(self,player,coords):
        
        with open("./Game/game_attributes.json","r") as f:
            gameatts=json.load(f)
        self.screen_x=gameatts["screen"]["width"]
        self.screen_y=gameatts["screen"]["height"]
        self.img=None
        match(MAP[str(coords)]): 
            
             
            case "Deep Ocean": self.img="#01579B"
            
            case"Mid-Depth Water":self.img="#0288D1"
            
            case "Shallow Reef / Coast": self.img="#4DD0E1"
            
            case "Grassland": self.img="#4CAF50"
            
            case "Beach / Sand": self.img="#F4E1A1"
            
            case "Forest": self.img="#2E7D32"
            
            case "Highland / Peak": self.img="#795548"
        for key in DUNGEON:
            if(str(coords)==key):
                self.img="black"
        self.grid=100
        self.pos = (int(((0+coords[0])*self.grid+player.pos[0])+self.screen_x//2),int(((0-coords[1])*self.grid+player.pos[1])+self.screen_y//2))
        
        self.image= pygame.Surface((self.grid,self.grid))
        if(self.img!=None):   
            self.image.fill(self.img)
        elif((coords[0]%2!=0 and coords[1]%2==0) or (coords[0]%2==0 and coords[1]%2!=0)):
            self.image.fill("green")
        else:
            self.image.fill("yellow")
                
        self.rect = self.image.get_rect()
        self.rect.center=self.pos


    
    
    def get_center(self,player):
        center=(int((((0-player.pos[0])-self.grid/2)//self.grid)+1),int((((0+player.pos[1])-self.grid/2)//self.grid)+1))
        return center

    def create_map(self,player):
        

        center = self.get_center(player)
        topleft=(center[0]-int(((self.screen_x/2)+self.grid)//self.grid),center[1]+int(((self.screen_y/2)+self.grid)//self.grid))
        obstacles=[]
        obstacles.clear
        i,j=topleft
        
        
        while(True):
            while(True):
                obstacle=Map(player,(i,j))
                
                if (obstacle.pos[1]< -2*(obstacle.grid) or obstacle.pos[1]> (self.screen_y+obstacle.grid)):
                    
                    break
                else:
                   
                    obstacles.append((obstacle.image,obstacle.rect))
                j-=1
            i+=1
            j=topleft[1]       

            if (obstacle.pos[0]< -2*(obstacle.grid) or obstacle.pos[0]> (self.screen_x+obstacle.grid)):
                break
        
        
        return obstacles

    def create_Obstacles(self,player):
        

        center = self.get_center(player)

        obstacles=[]
        obstacles.clear
        topleft=(center[0]-1,center[1]+1)
        i,j=topleft
        
        while(i<topleft[0]+3):
            while(j>topleft[1]-3):
                obstacle=Map(player,(i,j))
                
                
                match(MAP[str((i,j))]): 
            
             
                    case "Deep Ocean": pass
                        
                    case"Mid-Depth Water":pass
                        
                    case "Shallow Reef / Coast": pass
                        
                    case "Grassland": obstacles.append((obstacle.rect))
                        
                    case "Beach / Sand": obstacles.append((obstacle.rect))
                        
                    case "Forest": obstacles.append((obstacle.rect))
                        
                    case "Highland / Peak": obstacles.append((obstacle.rect))
                j-=1
            i+=1
            j=topleft[1]       

        
        
        return obstacles

    def create_Dungeons(self,player):
        

        center = self.get_center(player)

        dungeons=[]
        dungeons.clear
        topleft=(center[0]-1,center[1]+1)
        i,j=topleft
        
        while(i<topleft[0]+3):
            while(j>topleft[1]-3):
                obstacle=Map(player,(i,j))
                for key in DUNGEON:
                    if(str((i,j))==key):
                        dungeons.append((obstacle.rect))
                
                
                
                j-=1
            i+=1
            j=topleft[1]       
        
        
        
        return dungeons
        
    def update(self):
        pass
class DPlayer(Player):
    def __init__(self,coords,opt):
          
        with open("./Game/game_attributes.json","r") as f:
            gameatts=json.load(f)   
        self.ingame=True
        self.screen_x=gameatts["screen"]["width"]
        self.screen_y=gameatts["screen"]["height"]
        self.image=pygame.Surface((50,50))
        self.image.fill("red")
        self.rect=self.image.get_rect()
        self.rect.midbottom=(self.screen_x//2,self.screen_y//2)
        self.x=coords[0]
        self.y=coords[1]
        self.pos=(int(self.x),int(self.y)) 
        self.key={'w': True,'s': True,'a': True,'d': True}
        self.delta=20
        self.grid=100
        self.sprite=[(self.image,self.rect)]
    def movement(self):
        key=pygame.key.get_pressed()
        self.player_collision()
        if key[pygame.K_w]:
            self.player_collision()
            #if self.key['w']: self.y+=self.delta
            
            if  self.key['w']: 
                self.y+=self.delta
                self.image.fill("blue")
            else:
                self.image.fill("red")
            
        if key[pygame.K_s]:
            self.player_collision()
            #if self.key['s']: self.y-=self.delta
            
            if  self.key['s']: 
                self.y-=self.delta
                self.image.fill("blue")
            else:
                self.image.fill("red")
            
        if key[pygame.K_a]:
            self.player_collision()
            #if self.key['a']: self.x+=self.delta
            
            if  self.key['a']: 
                self.x+=self.delta
                self.image.fill("blue")
            else:
                self.image.fill("red")
            
        if key[pygame.K_d]:
            self.player_collision()
            #if self.key['d']: self.x-=self.delta
            
            if  self.key['d']: 
                self.x-=self.delta
                self.image.fill("blue")
            else:
                self.image.fill("red")
        if(self.Dungeon):self.image.fill("yellow")
        self.pos=(int(self.x),int(self.y))  
        with open("./Game/game_attributes.json","r") as f:
            gameatts=json.load(f) 
        
    
        self.screen_x=gameatts["screen"]["width"]
        self.screen_y=gameatts["screen"]["height"] 
        self.rect.midbottom=(self.screen_x//2,self.screen_y//2)
        with open("./Game/game_attributes.json","w") as f:
            json.dump(gameatts,f,indent=4)
    def player_collision(self):
        obstacle=Dungeon(self,(0,0))
        Obstacles=obstacle.create_Obstacles(self)
        Dungeons=obstacle.create_Dungeons(self)
        self.key={'w': True,'s': True,'a': True,'d': True}
        self.Dungeon = False
        pos=self.rect.midbottom
        
        for i in Obstacles:
            if i.collidepoint(pos[0],pos[1]+self.delta):
                self.key['s']=False
            if i.collidepoint(pos[0],pos[1]-self.delta):
                self.key['w']=False
            if i.collidepoint(pos[0]+self.delta,pos[1]):
                self.key['d']=False
            if i.collidepoint(pos[0]-self.delta,pos[1]):
                self.key['a']=False
    def update(self,opt):
        change_map(opt) 
        self.movement()
        self.get_coord_display()
        self.sprite=[(self.image,self.rect)]

class Dungeon(Map):
    def __init__(self,player,coords):

        with open("./Game/game_attributes.json","r") as f:
            gameatts=json.load(f)
        self.screen_x=gameatts["screen"]["width"]
        self.screen_y=gameatts["screen"]["height"]
        self.img=None
        self.grid=100
        self.pos = (int(((0+coords[0])*self.grid+player.pos[0])+self.screen_x//2),int(((0-coords[1])*self.grid+player.pos[1])+self.screen_y//2))
        
        match(MAP[str(coords)]): 
            
             
            case "Stone Wall": self.img="#01579B"
            
            case "Cobblestone Floor":self.img="#0288D1"
            
            case "Corridor Floor": self.img="#4DD0E1"
            
            case "Wooden Door": self.img="#4CAF50"
            
            case "Stone Pillar": self.img="#F4E1A1"
            
            case "Stairs Up": self.img="#2E7D32"
            
            case "Treasure Chest": self.img="#795548"
        
        
        
        self.image= pygame.Surface((self.grid,self.grid))
        if(self.img!=None):   
            self.image.fill(self.img)
        elif((coords[0]%2!=0 and coords[1]%2==0) or (coords[0]%2==0 and coords[1]%2!=0)):
            self.image.fill("green")
            pass
        else:
            self.image.fill("yellow")
            pass
                
        self.rect = self.image.get_rect()
        self.rect.center=self.pos
    def create_map(self,player):
        

        center = self.get_center(player)
        topleft=(center[0]-int(((self.screen_x/2)+self.grid)//self.grid),center[1]+int(((self.screen_y/2)+self.grid)//self.grid))
        obstacles=[]
        obstacles.clear
        i,j=topleft
        
        
        while(True):
            while(True):
                obstacle=Dungeon(player,(i,j))
                
                if (obstacle.pos[1]< -2*(obstacle.grid) or obstacle.pos[1]> (self.screen_y+obstacle.grid)):
                    
                    break
                else:
                   
                    obstacles.append((obstacle.image,obstacle.rect))
                j-=1
            i+=1
            j=topleft[1]       

            if (obstacle.pos[0]< -2*(obstacle.grid) or obstacle.pos[0]> (self.screen_x+obstacle.grid)):
                break
        
        
        return obstacles
    def create_Obstacles(self,player):
        

        center = self.get_center(player)

        obstacles=[]
        obstacles.clear
        topleft=(center[0]-1,center[1]+1)
        i,j=topleft
        
        while(i<topleft[0]+3):
            while(j>topleft[1]-3):
                obstacle=Dungeon(player,(i,j))
                
                
                match(MAP[str((i,j))]): 
            
             

            
             
                    case "Stone Wall": obstacles.append((obstacle.rect))
                    
                    case"Cobblestone Floor":pass
                    
                    case "Corridor Floor": pass
                    
                    case "Wooden Door": pass
                    
                    case "Stone Pillar": obstacles.append((obstacle.rect))
                    
                    case "Stairs Up": pass
                    
                    case "Treasure Chest": obstacles.append((obstacle.rect))
                j-=1
            i+=1
            j=topleft[1]       

        
        
        return obstacles

class Chest():
    def __init__(self):
        super().__init__()
    def update(self):
        pass





def game(screen,player,dplayer):
    if player.ingame:
        player.update()
        players = player.sprite
        coords = player.coords
        
        gamemap=Map(player,(0,0)).create_map(player)
        Display(screen,[gamemap,players,coords])
        
    else :
        dplayer.update(player.map)
        players=dplayer.sprite
        coords = dplayer.coords
        dmap=Dungeon(dplayer,(0,0)).create_map(dplayer)
        Display(screen,[dmap,players,coords])
