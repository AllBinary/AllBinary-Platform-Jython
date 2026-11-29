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
# package org.allbinary.graphics.j2me.workarea.tools

from __future__ import absolute_import, division, print_function, unicode_literals

import math
from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface


class SelectionTool(GraphicItemInterface):
    NAME = "Selection Tool"

    def _init_fields(self):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "canvasJPanel" not in vars(self): self.canvasJPanel = None
        self.active = True
        if "controlIdDown" not in vars(self): self.controlIdDown = False
        self.rectColor = Color(int(BasicColorFactory.getInstance().RED))
        self.startPoint = PointFactory.getInstance().ZERO_ZERO
        self.endPoint = self.startPoint
    

    def __init__(self, canvasJPanel):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        SelectionTool._init_fields(self)
        self.canvasJPanel = canvasJPanel
    

    def setColor(self, color):
        pass
    

    def getTreeNode(self):
        return None
    

    def getPointsInterface(self):
        return None
    

    def setPointsInterface(self, points):
        pass
    

    def isValid(self):
        return True
    

    def isActive(self):
        return self.active
    

    def deactivate(self):
        pass
    

    def activate(self):
        pass
    

    def setFulcrumPoint(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        pass
    

    # throws Exception
    def translate(self, x, y):
        pass
    

    def setRotate(self, theta):
        pass
    

    def addRotate(self, theta):
        pass
    

    def setAngle(self, angle):
        pass
    

    def addAngle(self, angle):
        pass
    

    def getAngle(self):
        return 0.0
    

    def makeSelection(self):
        from ab.org.allbinary.graphics.j2me.workarea.tools.LinesGraphicItem import LinesGraphicItem
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.math.RectangleCollisionPointUtil import RectangleCollisionPointUtil
        xRect = self.getXRect()
        xRect2 = abs(self.endPoint.getX() - self.startPoint.getX()) + xRect
        yRect = self.getYRect()
        yRect2 = abs(self.endPoint.getY() - self.startPoint.getY()) + yRect
        hashMap = self.canvasJPanel.getGraphicItemHashMap()
        graphicItemArray = hashMap.keySet().toArray()
        size = len(graphicItemArray)
        for index in range(0, size):
            item = hashMap.get(graphicItemArray[index])
            if item.getName() == LinesGraphicItem.getStaticName():
                if RectangleCollisionPointUtil.allPointsInsideCell(xRect, yRect, xRect2, yRect2, item.getPointsInterface().getPoints(), self.canvasJPanel.getXPixelsPerWorkAreaPixel(), self.canvasJPanel.getYPixelsPerWorkAreaPixel()):
                    item.setColor(Color.YELLOW)
                    item.activate()
                elif not (self.controlIdDown):
                    item.setColor(Color.WHITE)
                    item.deactivate()
    

    def getXRect(self):
        xDiff = self.endPoint.getX() - self.startPoint.getX()
        xRect = self.startPoint.getX()
        if xDiff < 0:
            xRect = self.endPoint.getX()
        return xRect
    

    def getYRect(self):
        yDiff = self.endPoint.getY() - self.startPoint.getY()
        yRect = self.startPoint.getY()
        if yDiff < 0:
            yRect = self.endPoint.getY()
        return yRect
    

    def paint(self, g, canvasAngle, dimension, x, y):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.IntegerDimension import IntegerDimension
        g.setColor(self.rectColor)
        xRect = self.getXRect()
        width = abs(self.endPoint.getX() - self.startPoint.getX())
        yRect = self.getYRect()
        height = abs(self.endPoint.getY() - self.startPoint.getY())
        g.drawRect(xRect, yRect, width, height)
    

    # throws Exception
    def toDom(self, canvasDom):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
        from ab.org.w3c.dom.Node import Node
        return None
    

    def removePoint(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return None
    

    def addPoint(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        pass
    

    def getName(self):
        return SelectionTool.NAME
    

    @staticmethod
    def getStaticName():
        return SelectionTool.NAME
    

    def mouseClicked(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        pass
    

    def mouseMoved(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        pass
    

    def mouseEntered(self, mouseEvent):
        pass
    

    def mouseExited(self, mouseEvent):
        pass
    

    def mousePressed(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        from ab.org.allbinary.graphics.j2me.workarea.tools.MouseStrings import MouseStrings
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        self.logUtil.putF(self.commonStrings.START, self, MouseStrings.getInstance().MOUSE_PRESSED)
        self.startPoint = PointFactory.getInstance().createXY(mouseEvent.getX(), mouseEvent.getY())
        self.endPoint = self.startPoint
    

    def mouseReleased(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        from ab.org.allbinary.graphics.j2me.workarea.tools.MouseStrings import MouseStrings
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        self.logUtil.putF(self.commonStrings.START, self, MouseStrings.getInstance().MOUSE_RELEASED)
        self.endPoint = PointFactory.getInstance().createXY(mouseEvent.getX(), mouseEvent.getY())
        self.active = False
        self.makeSelection()
    

    def mouseDragged(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        self.endPoint = PointFactory.getInstance().createXY(mouseEvent.getX(), mouseEvent.getY())
    

    def keyPressed(self, keyEvent):
        if keyEvent.getKeyCode() == keyEvent.VK_CONTROL:
            self.controlIdDown = True
    

    def keyReleased(self, keyEvent):
        if keyEvent.getKeyCode() == keyEvent.VK_CONTROL:
            self.controlIdDown = False
    

    def keyTyped(self, keyEvent):
        pass
    

    # throws Exception
    def duplicate(self):
        return None
# from java.awt.Color import Color
# from java.awt.Graphics import Graphics
# from java.util.HashMap import HashMap
# from javax.swing.tree.MutableTreeNode import MutableTreeNode
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
# from org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
# from org.allbinary.graphics.j2me.workarea.canvas.IntegerDimension import IntegerDimension
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.math.RectangleCollisionPointUtil import RectangleCollisionPointUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Node import Node
# from java.awt.event.KeyEvent import KeyEvent
# from java.awt.event.MouseEvent import MouseEvent


