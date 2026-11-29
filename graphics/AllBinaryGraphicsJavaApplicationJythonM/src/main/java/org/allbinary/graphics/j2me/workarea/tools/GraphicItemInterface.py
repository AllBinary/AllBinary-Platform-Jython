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



# Java interface
class GraphicItemInterface(object):
    

    def getName(self):
        raise NotImplementedError()
    

    def setColor(self, color):
        raise NotImplementedError()
    

    def getTreeNode(self):
        raise NotImplementedError()
    

    def getPointsInterface(self):
        raise NotImplementedError()
    

    def setPointsInterface(self, points):
        raise NotImplementedError()
    

    def isValid(self):
        raise NotImplementedError()
    

    def isActive(self):
        raise NotImplementedError()
    

    def deactivate(self):
        raise NotImplementedError()
    

    def activate(self):
        raise NotImplementedError()
    

    def setFulcrumPoint(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        raise NotImplementedError()
    

    # throws Exception
    def translate(self, x, y):
        raise NotImplementedError()
    

    def setRotate(self, theta):
        raise NotImplementedError()
    

    def addRotate(self, theta):
        raise NotImplementedError()
    

    def setAngle(self, angle):
        raise NotImplementedError()
    

    def addAngle(self, angle):
        raise NotImplementedError()
    

    def getAngle(self):
        raise NotImplementedError()
    

    def paint(self, g, canvasAngle, dimension, x, y):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.IntegerDimension import IntegerDimension
        raise NotImplementedError()
    

    # throws Exception
    def toDom(self, canvasDom):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
        from ab.org.w3c.dom.Node import Node
        raise NotImplementedError()
    

    def removePoint(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        raise NotImplementedError()
    

    def addPoint(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        raise NotImplementedError()
    

    def mouseClicked(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        raise NotImplementedError()
    

    def mouseEntered(self, mouseEvent):
        raise NotImplementedError()
    

    def mouseExited(self, mouseEvent):
        raise NotImplementedError()
    

    def mousePressed(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        raise NotImplementedError()
    

    def mouseReleased(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        raise NotImplementedError()
    

    def mouseDragged(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        raise NotImplementedError()
    

    def mouseMoved(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        raise NotImplementedError()
    

    def keyPressed(self, keyEvent):
        raise NotImplementedError()
    

    def keyReleased(self, keyEvent):
        raise NotImplementedError()
    

    def keyTyped(self, keyEvent):
        raise NotImplementedError()
    

    # throws Exception
    def duplicate(self):
        raise NotImplementedError()
# from java.awt.Color import Color
# from java.awt.Graphics import Graphics
# from javax.swing.tree.MutableTreeNode import MutableTreeNode
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
# from org.allbinary.graphics.j2me.workarea.canvas.IntegerDimension import IntegerDimension
# from org.w3c.dom.Node import Node
# from java.awt.event.KeyEvent import KeyEvent
# from java.awt.event.MouseEvent import MouseEvent


