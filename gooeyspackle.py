import pygame
import subprocess
import time

from elements import *
import conf



def draw(win):
    win.fill(conf.backCol)

    for text in conf.textList:
        text.draw(win)
    
    for butt in conf.sinkButts:
        butt.draw(win)

    for butt in conf.sourceButts:
        butt.draw(win)

    pygame.display.update()



if __name__ == '__main__':
    pygame.init()
    pygame.font.init()
    win     = pygame.display.set_mode(conf.winSize, pygame.RESIZABLE)    
    pygame.display.set_caption('Gooey Spackle')


    lastUpdate  = 0
    updateStatus()
    updateButts()


    run     = True
    cock    = pygame.time.Clock()
    while run:

        for event in pygame.event.get():
            conf.winSize    = pygame.display.get_surface().get_size()
            pos             = pygame.mouse.get_pos()
            
            if event.type == pygame.QUIT:
                run = False
        
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 4:
                    if conf.scroll > 0:
                        conf.scroll -= conf.scrollMod
                    else: 
                        conf.scroll = 0
                if event.button == 5:
                    sb = conf.sourceButts[-1]
                    if 0 < sb.scaledSize[1] + sb.scaledSize[3] > conf.winSize[1]:
                        conf.scroll += conf.scrollMod
                    else:
                        pass


            for sinkButt, sourceButt in zip(conf.sinkButts, conf.sourceButts):
                sinkButt.hover(pos)
                sourceButt.hover(pos)

                if sinkButt.click(event, pos):
                    setDefault(sinkButt, 'Sink')
                    updateButts()

                if sourceButt.click(event, pos):
                    setDefault(sourceButt, 'Source')
                    updateButts()


        now = time.time()
        if now - lastUpdate >= conf.updateFreq:
            updateStatus()
            lastUpdate = now

                        
        BigCock = cock.tick(144) / 1000
        draw(win)


    pygame.quit()

