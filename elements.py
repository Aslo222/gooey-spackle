import pygame
import os
import subprocess
import re
import json

import conf

class button():
    def __init__(self, size, color, textCol=conf.fontCol, text='', ID=None, active=False, textSize=conf.fontSize, autoScale=True, clamp=True, ot=True):
        self.size       = size
        self.scaledSize = pygame.Rect(size[0],size[1],size[2],size[3])
        self.ot         = ot
        self.color      = color
        self.col        = color
        self.textCol    = textCol
        self.text       = text
        self.ogText     = text
        self.textSize   = textSize
        self.ID         = ID
        self.active     = active
        self.autoScale  = autoScale
        self.clamp      = clamp


    def draw(self, surface):
        scalingX            = conf.winSize[0] / conf.startWinSize[0]
        scalingY            = conf.winSize[1] / conf.startWinSize[1]
        if self.clamp and conf.winSize[1]  < conf.startWinSize[1]: #wacky clamp
            scalingY        = conf.startWinSize[1] / conf.startWinSize[1]

        self.scaledSize     = pygame.Rect(self.size[0]*scalingX, self.size[1]*scalingY - conf.scroll, 
                                           self.size[2]*scalingX, self.size[3]*scalingY)
        
        if self.ot:
            pygame.draw.rect(surface, conf.secondCol, self.scaledSize.inflate(scalingX*10, scalingY*10))
        pygame.draw.rect(surface, self.col, self.scaledSize)

        if self.text != '':
            fontText    = conf.makeText(self.text, self.textCol, int(self.textSize * (scalingY * 2)) )
            surface.blit(fontText, (self.scaledSize[0]+20, 
                                self.scaledSize[1] + (self.scaledSize[3]/2 - fontText.get_height()/2)
                                ))


    def hover(self, pos):
        if not self.active:
            if pos[0] > self.scaledSize[0] and pos[0] < self.scaledSize[0] + self.scaledSize[2]:
                if pos[1] > self.scaledSize[1] and pos[1] < self.scaledSize[1] + self.scaledSize[3]:
                    self.col = self.color[0] / 1.5, self.color[1] / 1.5, self.color[2] / 1.5
                    return True
            self.col = self.color
        else:
            self.col = self.color[0] / 1.5, self.color[1] / 1.5, self.color[2] / 1.5

        return False


    def click(self, event, pos):
        if self.hover(pos):
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                return True
        else:
            return False



def extractLines(lines, header, cleanList, header2=None, capturing=False):
    lines = lines.splitlines()
    uglyList = []


    for line in lines:
        if header in line:
            capturing   = True

        elif header2 in line:
            capturing   = True

        elif capturing:
            if line.strip().startswith('│'):
                if '[Stream/Input/Audio/Internal]' in line or '[Stream/Output/Audio/Internal]' in line or 'loopback' in line:
                    pass
                else:
                    uglyList.append(line)
            else:
                capturing   = False

        if 'Video' in line:
            break

    for section in uglyList:
        cleaned = re.sub(r"(├─|│)", '', section).strip()
        cleaned = re.sub(r'\s*\[.*?\]', '', cleaned)
        if cleaned:
            cleanList.append(cleaned)



def getInfo(cleanList, sors, pwDump, cleanDict={}):
    cleanDict   = {}
    uglyDict    = {}
 
    for section in cleanList:
        if '* ' in section:
            uglyDict[section.split('. ')[1].strip()] = [ int(section.split('.')[0].lstrip('* ').strip()), True ]

        else:
            uglyDict[section.split('. ')[1].strip()] = [ int(section.split('.')[0]), False ]


    for item in pwDump:
        props       = item.get('info', {}).get('props', {})

        ID          = item.get('id')
        name        = props.get('node.name')
        desc        = props.get('node.description')
        mediaType   = props.get('media.class')

        if not (desc and mediaType):
            continue
        
        if sors == 'sinks' and mediaType == 'Audio/Sink':
            if 'bluez' in name and uglyDict[name] != None:
                cleanDict[desc] = [ID, uglyDict[name][1]]
            else:
                cleanDict[desc] = [ID, uglyDict[desc][1]]
        elif sors == 'sources' and mediaType == 'Audio/Source':
            if 'bluez' in name and uglyDict[name] != None:
                cleanDict[desc] = [ID, uglyDict[name][1]]
            else:
                cleanDict[desc] = [ID, uglyDict[desc][1]]
    
    return cleanDict



def getStatus():
    sinks   = []
    sources = []

    try:
        result  = subprocess.run(['wpctl',
                                  'status'], 
                                 capture_output=True, text=True )

        lines   = result.stdout.strip()

        extractLines(lines, 'Sinks', sinks, header2='Filters')
        extractLines(lines, 'Sources', sources, header2='Filters')
        

        if sinks + sources == conf.oldStatus:
            return
        else:
            conf.oldStatus  = sinks + sources
            conf.doUpdate   = True


    except Exception as e:
        print(str(e))
    
    
    pwDump = subprocess.run( ['pw-dump'], capture_output=True, text=True )
    pwDump = json.loads(pwDump.stdout)
    
    conf.sinkDict   = getInfo(sinks, 'sinks', pwDump, cleanDict=conf.sinkDict)
    conf.sourceDict = getInfo(sources, 'sources', pwDump, cleanDict=conf.sourceDict)



def createButts(Dict, text, offset=0):
    buttList    = []
    
    conf.textList.append( button((0,offset, conf.startWinSize[0], 50), conf.backCol, text=text, ot=False) )
    offset += 70

    for item, values in Dict.items():
        buttList.append( button((0,offset, conf.startWinSize[0], 50), 
                                conf.primeCol, text=f' | {values[0]} | {item}', ID=values[0], active=values[1]) )
        offset += 70
    
    return buttList, offset
        


def setDefault(butt, sors):
    try:
        subprocess.run(['wpctl',
                        'set-default',
                        f'{butt.ID}'], 
                       text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if sors == 'Sink':
            conf.activeSink = butt.ID
        elif sors == 'Source':
            conf.activeSource = butt.ID

    except Exception as e:
        print(str(e))



def updateButts():
    for sinkButt, sourceButt in zip(conf.sinkButts, conf.sourceButts):
        if sinkButt.ID == conf.activeSink:
            sinkButt.active = True
            sinkButt.text=f'*{sinkButt.ogText}'
        else:
            sinkButt.active = False
            sinkButt.text=f' {sinkButt.ogText}'

        if sourceButt.ID == conf.activeSource:
            sourceButt.active = True
            sourceButt.text=f'*{sourceButt.ogText}'
        else:
            sourceButt.active = False
            sourceButt.text=f' {sourceButt.ogText}'



def updateStatus():
    getStatus()


    if conf.doUpdate:
        conf.sinkButts, offset   = createButts(conf.sinkDict, 'Sinks:') 
        conf.sourceButts, offset = createButts(conf.sourceDict, 'Sources:', offset)

        for sinkButt, sourceButt in zip(conf.sinkButts, conf.sourceButts):
            if sinkButt.active:
                conf.activeSink = sinkButt.ID
            if sourceButt.active:
                conf.activeSource = sourceButt.ID

        updateButts()

        conf.doUpdate = False


