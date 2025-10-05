from asyncio.mixins import _global_lock
from panda3d.core import *
from direct.showbase.ShowBase import ShowBase
from random import *
#from time import *
# from map import Map
# from hero import Hero

class Mine(ShowBase):
    def __init__(self, fStartDirect=True, windowType=None):
        super().__init__(fStartDirect, windowType)
        # self.land = Map(self)
        # self.hero = Hero(self, (0, 0, 1), self.land)
        self.cameraBind()
        self.setBackgroundColor(0, 0, 1)
        # self.camLens.setFov(90)
        self.Player()
        self.Road()
        self.Env()
        self.isCameraOn = True
        # self.Over()

        



        self.RdL = 0
        self.CD = 0
        self.line = 1
        self.cam = 0

        self.accept('space', self.changeView)

        self.accept('e', self.right)
        self.accept('q', self.left)
#блоки models/box models/smiley
        self.blocks = []
        self.box_model = self.loader.loadModel("models/smiley")
        self.box_model.setScale(10)
        new_texture = self.loader.loadTexture("meteor.png")
        self.box_model.setTexture(new_texture, 1)
        # self.box_model.setTexture(self.loader.loadTexture("block.png"), 1)
        
        self.Spawn()
        self.FBL()
        
        self.taskMgr.add(self.update_blocks, "update_blocks_task")
        # self.taskMgr.doMethodLater(randint(1, 3), self.Spawn, "spawn_block_task")
        self.counter = 0
        
        self.counter_text = OnscreenText(
            text = str(self.counter),
            scale = 0.1,
            pos = (0.9, 0.9),
            fg = (1, 1, 1, 1),
            align = TextNode.A_right,
            parent = base.a2dTopRight
        )
        
        self.taskMgr.add(self.update_counter, "update_counter")
    
    def update_counter(self, task):
        self.counter += 1
        self.counter_text.setText(str(self.counter))
        return task.again

    def Player(self):
        self.player = self.loader.loadModel('Fighter.egg')
        # self.player.loader.loadTexture('block.png')
        # self.player.setPos(80, 10, 0)
        self.player.reparentTo(self.render)
        self.player.setPos(210, 0, 100) 
        # 325, 500, 200.8
        self.player.setScale(13, 40, 10.8)
        # self.player.setTexture(self.loader.loadTexture('block.png'))
        self.player.setTexture(self.loader.loadTexture('Player.png'))
    def Over(self):
        self.end = self.loader.loadModel('block.egg')
        self.end.reparentTo(self.render)
        self.end.setPos(450, -500, 3000)
        self.end.setScale(1000, 1 , 800)
        self.end.setTexture(self.loader.loadTexture('over.png'))


        self.disableMouse()
        self.camera.setPos(450, -1000, 3000)



    def cameraBind(self):
        self.disableMouse()
        self.camLens.setFov(90)
        # self.camera.reparentTo(self.player)
        # self.camera.setPos(1.3, -3.2, 1.5)
        self.camera.setPos(450, -2000, 800)

        #180
        self.camera.setH(0)
        self.camera.setP(0)
        self.camera.setR(0)
        self.isCameraOn = True
    def cameraUp(self):
        self.enableMouse()
        self.camera.reparentTo(self.render)
        pos = self.player.getPos()
        self.mouseInterfaceNode.setPos(-pos[0], -pos[1], -pos[2] -3)
        self.isCameraOn = False
    def changeView(self):
        if self.isCameraOn == True:
            self.cameraUp()
        else:
            self.cameraBind()

    def right(self):
        if self.line < 4:
            self.line += 1
            if self.line == 0:
                self.player.setPos(-150, 0, 10)
            if self.line == 1:
                self.player.setPos(210, 0, 10)
            if self.line == 2:
                self.player.setPos(800, 0, 10)
            if self.line == 3:
                self.player.setPos(1200, 0, 10)

        if self.line >= 4:
            print("Нет")
        

    def left(self):
        if self.line > 0:
            self.line -= 1
            if self.line == 0:
                self.player.setPos(-200, 0, 10)
            if self.line == 1:
                self.player.setPos(210, 0, 10)
            if self.line == 2:
                self.player.setPos(800, 0, 10)
            if self.line == 4:
                self.player.setPos(1200, 0, 10)

        if self.line <= 0:
            print("Нет")
        
    def Env(self):
        self.forestR = self.loader.loadModel('block.egg')
        self.forestR.reparentTo(self.render)
        self.forestR.setScale(5, 40000, 2500)
        self.forestR.setPos(1500, 1000, 1000)
        self.forestR.setTexture(self.loader.loadTexture('space.png'))

        self.forestL = self.loader.loadModel('block.egg')
        self.forestL.reparentTo(self.render)
        self.forestL.setScale(5, 40000, 2500)
        self.forestL.setPos(-500, 1000, 1000)
        self.forestL.setTexture(self.loader.loadTexture('space.png'))

        self.sky = self.loader.loadModel('block.egg')
        self.sky.reparentTo(self.render)
        self.sky.setScale(2000, 40000, 1)
        self.sky.setPos(500, 0, 2000)
        self.sky.setTexture(self.loader.loadTexture('space.png'))

        self.tum = self.loader.loadModel('block.egg')
        self.tum.reparentTo(self.render)
        self.tum.setScale(2000, 1 , 2500)
        self.tum.setPos(500, 19000, 1000)
        self.tum.setTexture(self.loader.loadTexture('space.png'))


        

    def Road(self):
        self.road = self.loader.loadModel('block.egg')
        self.road.reparentTo(self.render)
        self.road.setScale(1000, 20000, 5)
        self.road.setPos(-8, 42, 0)
        self.road.setTexture(self.loader.loadTexture('space.png'))
        self.road1 = self.loader.loadModel('block.egg')
        self.road1.reparentTo(self.render)
        self.road1.setScale(1000, 20000, 5)
        self.road1.setPos(992, 42, 0)
        self.road1.setTexture(self.loader.loadTexture('space.png'))

        self.road2 = self.loader.loadModel('block.egg')
        self.road2.reparentTo(self.render)
        self.road2.setScale(1000, 20000, 5)
        self.road2.setPos(-8, 20000, 0)
        self.road2.setTexture(self.loader.loadTexture('space.png'))
        self.road3 = self.loader.loadModel('block.egg')
        self.road3.reparentTo(self.render)
        self.road3.setScale(1000, 20000, 5)
        self.road3.setPos(992, 20000, 0)
        self.road3.setTexture(self.loader.loadTexture('space.png'))

    def Spawn(self, *args):
        self.Rdl = randint(1, 4)
        if self.Rdl == 1:
            line_x = -200
        if self.Rdl == 2:
            line_x = 210
        if self.Rdl == 3:
            line_x = 800
        if self.Rdl == 4:
            line_x = 1200

        block = self.box_model.copyTo(self.render)
        H = randint(100, 200)
        block.setPos(line_x, 20000, H)
        SC = randint(165, 200)
        SCZ = randint(160, 171)
        block.setScale(SC, 500, SCZ)

        self.blocks.append({
            'node': block,
            'speed': randint(3, 7)
        })
        #random.uniform(1, 5)
        
        self.taskMgr.doMethodLater(random(), 
                                 self.Spawn, 
                                 "spawn_block_task")
        
    def update_blocks(self, task):
        dt = globalClock.getDt()  # Время с последнего кадра
    
        for block in self.blocks[:]:  
        # передвижение
            block['node'].setY(block['node'], -block['speed'] * dt)
            if (block['node'].getY() <= 503) and (block['node'].getY() > 100) and (block['node'].getX() == self.player.getX()):
                
                self.Over()


        # удаление блоков
            if block['node'].getY() < -1500:
                block['node'].removeNode()
                self.blocks.remove(block)
        
        return task.cont 
    
        

    




    def FBL(self):
        pass



game = Mine()
game.run()