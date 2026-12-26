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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class GraphicItemInterface(object):
    

    def getName(self):
        raise NotImplementedError()
    

    @java_hints(color="Color")
    def setColor(self, color):
        raise NotImplementedError()
    

    def getTreeNode(self):
        raise NotImplementedError()
    

    def getPointsInterface(self):
        raise NotImplementedError()
    

    @java_hints(points="Points")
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
    

    @java_hints(point="GPoint")
    def setFulcrumPoint(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(x="int", y="int")
    def translate(self, x, y):
        raise NotImplementedError()
    

    @java_hints(theta="float")
    def setRotate(self, theta):
        raise NotImplementedError()
    

    @java_hints(theta="float")
    def addRotate(self, theta):
        raise NotImplementedError()
    

    @java_hints(angle="float")
    def setAngle(self, angle):
        raise NotImplementedError()
    

    @java_hints(angle="float")
    def addAngle(self, angle):
        raise NotImplementedError()
    

    def getAngle(self):
        raise NotImplementedError()
    

    @java_hints(g="Graphics", canvasAngle="float", dimension="IntegerDimension", x="int", y="int")
    def paint(self, g, canvasAngle, dimension, x, y):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.IntegerDimension import IntegerDimension
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(canvasDom="CanvasDom")
    def toDom(self, canvasDom):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
        from ab.org.w3c.dom.Node import Node
        raise NotImplementedError()
    

    def removePoint(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        raise NotImplementedError()
    

    @java_hints(point="GPoint")
    def addPoint(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        raise NotImplementedError()
    

    @java_hints(mouseEvent="MouseEvent", xPixelsPerCell="int", yPixelsPerCell="int")
    def mouseClicked(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        raise NotImplementedError()
    

    @java_hints(mouseEvent="MouseEvent")
    def mouseEntered(self, mouseEvent):
        raise NotImplementedError()
    

    @java_hints(mouseEvent="MouseEvent")
    def mouseExited(self, mouseEvent):
        raise NotImplementedError()
    

    @java_hints(mouseEvent="MouseEvent", xPixelsPerCell="int", yPixelsPerCell="int")
    def mousePressed(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        raise NotImplementedError()
    

    @java_hints(mouseEvent="MouseEvent", xPixelsPerCell="int", yPixelsPerCell="int")
    def mouseReleased(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        raise NotImplementedError()
    

    @java_hints(mouseEvent="MouseEvent", xPixelsPerCell="int", yPixelsPerCell="int")
    def mouseDragged(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        raise NotImplementedError()
    

    @java_hints(mouseEvent="MouseEvent", xPixelsPerCell="int", yPixelsPerCell="int")
    def mouseMoved(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        raise NotImplementedError()
    

    @java_hints(keyEvent="KeyEvent")
    def keyPressed(self, keyEvent):
        raise NotImplementedError()
    

    @java_hints(keyEvent="KeyEvent")
    def keyReleased(self, keyEvent):
        raise NotImplementedError()
    

    @java_hints(keyEvent="KeyEvent")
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


