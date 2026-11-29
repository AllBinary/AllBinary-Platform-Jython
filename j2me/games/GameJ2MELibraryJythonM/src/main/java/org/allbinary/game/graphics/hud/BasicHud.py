# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#   
# Generated Code Do Not Modify
# package org.allbinary.game.graphics.hud

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface


class BasicHud(UpdateMyFontInterface):

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.canvasStrings = CanvasStrings.getInstance()
        self.basicSetColorUtil = BasicColorSetUtil.getInstance()
        self.displayInfo = DisplayInfoSingleton.getInstance()
        self.updateMyFontProcessor = UpdateMyFontProcessor(self)
        self.myFontProcessor = self.updateMyFontProcessor
        if "location" not in vars(self): self.location = 0
        if "direction" not in vars(self): self.direction = 0
        if "bufferZone" not in vars(self): self.bufferZone = 0
        if "bufferZoneY" not in vars(self): self.bufferZoneY = 0
        self.hudGraphicsPosition = HudGraphicsPosition.NULL_HUD_GRAPHICS_POSITION
        if "x" not in vars(self): self.x = 0
        if "y" not in vars(self): self.y = 0
        self.basicColor = BasicColorFactory.getInstance().BLACK
        if "color" not in vars(self): self.color = 0
        if "updateMaxWidth" not in vars(self): self.updateMaxWidth = 0
        if "updateMaxHeight" not in vars(self): self.updateMaxHeight = 0
        if "offsetY" not in vars(self): self.offsetY = 0
    

    def __init__(self, location, direction, bufferZone, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        BasicHud._init_fields(self)
        self.setLocation(location)
        self.setDirection(direction)
        self.setBufferZone(bufferZone)
        self.onDisplayChangeEvent(DisplayInfoSingleton.getInstance().displayChangeEvent)
        self.setBasicColorP(basicColor)
        self.color = int(basicColor)
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.hudGraphicsPosition = self.getHudGraphicsPositionWH(self.displayInfo.getLastWidth(), self.displayInfo.getLastHeight(), self.updateMaxWidth, self.updateMaxHeight)
            self.x = self.hudGraphicsPosition.getPoint().getX()
            self.setY(self.hudGraphicsPosition.getPoint().getY())
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, self.canvasStrings.ON_DISPLAY_CHANGE_EVENT, e)
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def getLocation(self):
        return self.location
    

    def getDirection(self):
        return self.direction
    

    # throws Exception
    def getHudGraphicsPositionWH(self, width, height, maxWidth, maxHeight):
        from ab.org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
        from ab.org.allbinary.game.graphics.hud.HudGraphicsPosition import HudGraphicsPosition
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.Anchor import Anchor
        x = 0
        y = 0
        anchor = 0
        basicHudFactory = BasicHudFactory.getInstance()
        if basicHudFactory.BOTTOMLEFT == self.getLocation():
            x = self.bufferZone + 2
            y = height - maxHeight - self.bufferZone
            anchor = Graphics.BOTTOM & Graphics.LEFT
        elif basicHudFactory.BOTTOMRIGHT == self.getLocation():
            x = width - maxWidth
            y = height - maxHeight - self.bufferZone
            anchor = Graphics.BOTTOM & Graphics.RIGHT
        elif basicHudFactory.TOPLEFT == self.getLocation():
            x = self.bufferZone + 2
            y = self.bufferZoneY
            anchor = Anchor.TOP_LEFT
        elif basicHudFactory.TOPRIGHT == self.getLocation():
            x = width - maxWidth
            y = self.bufferZoneY
            anchor = Graphics.TOP & Graphics.RIGHT
        elif basicHudFactory.TOPCENTER == self.getLocation():
            x = (int((width - maxWidth) / 2))
            y = self.bufferZoneY
            anchor = Graphics.TOP & Graphics.HCENTER
        elif basicHudFactory.BOTTOMCENTER == self.getLocation():
            x = (int((width - maxWidth) / 2))
            y = height - maxHeight - self.bufferZone
            anchor = Graphics.BOTTOM & Graphics.HCENTER
        elif basicHudFactory.ABSOLUTE == self.getLocation():
            x = maxHeight
            y = maxWidth
            anchor = 0
        return HudGraphicsPosition(self.getPoint(x, y), anchor)
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    def onDisplayChangeEvent(self, displayChangeEvent):
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        self.myFontProcessor = self.updateMyFontProcessor
    

    def getPoint(self, x, y):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        return PointFactory.getInstance().createXY(x, y)
    

    def getBufferZone(self):
        return self.bufferZone
    

    def setBufferZone(self, bufferZone):
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        self.bufferZone = bufferZone
        if java_predicate(J2MEUtil, "isHTML"):
            self.bufferZoneY = self.bufferZone
        else:
            self.bufferZoneY = self.bufferZone + 5
    

    def setLocation(self, location):
        self.location = location
    

    def setDirection(self, direction):
        self.direction = direction
    

    def getHudGraphicsPosition(self):
        return self.hudGraphicsPosition
    

    def getColor(self):
        return self.color
    

    def getX(self):
        return self.x
    

    def setX(self, x):
        self.x = x
    

    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.basicColor = basicColor
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.basicColor
    

    def setY(self, y):
        self.y = y
    

    def getY(self):
        return self.y
    

    def paintSSO(self, graphics, string, string2, offset):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        self.basicSetColorUtil.setBasicColorP(graphics, self.getBasicColorP())
        graphics.drawString(string, self.x, self.getY(), self.hudGraphicsPosition.getAnchor())
        graphics.drawString(string2, self.x + offset, self.getY(), self.hudGraphicsPosition.getAnchor())
    

    def paintSSOO(self, graphics, string, string2, offset, offset2):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        graphics.setColor(self.getColor())
        graphics.drawString(string, self.x + offset, self.getY(), self.hudGraphicsPosition.getAnchor())
        graphics.drawString(string2, self.x + offset2, self.getY(), self.hudGraphicsPosition.getAnchor())
    

    def paintDXY(self, graphics, charArray, offset, len_, charArray2, offset2, len2, xOffset, xOffset2):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        self.basicSetColorUtil.setBasicColorP(graphics, self.getBasicColorP())
        y = self.getY()
        graphics.drawChars(charArray, offset, len_, self.x + xOffset, y, self.hudGraphicsPosition.getAnchor())
        graphics.drawChars(charArray2, offset2, len2, self.x + xOffset2, y, self.hudGraphicsPosition.getAnchor())
    

    def paintDX(self, graphics, charArray, offset, len_, charArray2, offset2, len2, xOffset):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        self.basicSetColorUtil.setBasicColorP(graphics, self.getBasicColorP())
        y = self.getY()
        graphics.drawChars(charArray, offset, len_, self.x, y, self.hudGraphicsPosition.getAnchor())
        graphics.drawChars(charArray2, offset2, len2, self.x + xOffset, y, self.hudGraphicsPosition.getAnchor())
    

    def paintOffsetAndLength(self, graphics, charArray, offset, len_):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        self.basicSetColorUtil.setBasicColorP(graphics, self.getBasicColorP())
        y = self.getY()
        graphics.drawChars(charArray, offset, len_, self.x, y, self.hudGraphicsPosition.getAnchor())
    

    def paintString(self, graphics, string):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        self.basicSetColorUtil.setBasicColorP(graphics, self.getBasicColorP())
        y = self.getY() + self.offsetY
        graphics.drawString(string, self.x, y, self.hudGraphicsPosition.getAnchor())
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.game.graphics.hud.HudGraphicsPosition import HudGraphicsPosition


