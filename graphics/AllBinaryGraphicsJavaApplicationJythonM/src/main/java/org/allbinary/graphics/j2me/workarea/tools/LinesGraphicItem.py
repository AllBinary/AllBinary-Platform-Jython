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

import math
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface


class LinesGraphicItem(GraphicItemInterface):
    RECT = "rect"
    ARC = "arc"
    STRING = "string"
    CHAR = "char"
    IMAGE = "image"
    item = 0
    NAME = "Line Tool"
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameInputStrings import GameInputStrings
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.gameInputStrings = GameInputStrings.getInstance()
        if "treeNode" not in vars(self): self.treeNode = None
        if "pointTreeNodeVector" not in vars(self): self.pointTreeNodeVector = None
        if "currentMousePoint" not in vars(self): self.currentMousePoint = None
        if "fulcrumPoint" not in vars(self): self.fulcrumPoint = None
        self.active = False
        self.theta = 0.0
        self.color = Color(int(BasicColorFactory.getInstance().WHITE))
        if "points" not in vars(self): self.points = None

    def __init__(self, *args):
        if len(args) == 0:
            LinesGraphicItem._constructor0(self, *args)
        elif len(args) == 1:
            LinesGraphicItem._constructor1(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.graphics.j2me.workarea.tools.Points import Points
        LinesGraphicItem._init_fields(self)
        self.points = Points()
        try:
            self.init()
            self.active = True
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CONSTRUCTOR, e)
    

    @java_hints(linesNode="Node")
    def _constructor1(self, linesNode):
        from ab.org.allbinary.graphics.j2me.workarea.tools.Points import Points
        from ab.org.allbinary.graphics.j2me.workarea.tools.PointsDomUtil import PointsDomUtil
        from ab.org.allbinary.graphics.j2me.workarea.tools.PointsDomUtil import PointsDomUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.dom.DomHelper import DomHelper
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.w3c.dom.Node import Node
        LinesGraphicItem._init_fields(self)
        self.points = Points()
        self.init()
        self.active = False
        lineNodes = DomHelper.getInstance().getWithoutTextNodes(linesNode.getChildNodes())
        numberOfLines = lineNodes.size()
        for index in range(0, numberOfLines):
            lineNode = lineNodes.get(index)
            pointNodes = DomHelper.getInstance().getWithoutTextNodes(lineNode.getChildNodes())
            pointOneNode = DomHelper.getInstance().searchNodeList(PointsDomUtil.getInstance().POINTONE, pointNodes)
            (getattr(self, "addPoint_j1_1", self.addPoint) if type(self).__name__ == "LinesGraphicItem" else self.addPoint)(pointOneNode.getChildNodes())
            if index == (_jw if [_jw for _jw in (numberOfLines - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                pointTwoNode = DomHelper.getInstance().searchNodeList(PointsDomUtil.getInstance().POINTTWO, pointNodes)
                (getattr(self, "addPoint_j1_1", self.addPoint) if type(self).__name__ == "LinesGraphicItem" else self.addPoint)(pointTwoNode.getChildNodes())
        if numberOfLines == 0:
            raise Exception("Lines node does not contain a line")
    

    # throws Exception
    def init(self):
        from ab.org.allbinary.graphics.j2me.workarea.tools.PointsDomUtil import PointsDomUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        self.treeNode = DefaultMutableTreeNode((_js if [_js for _js in (PointsDomUtil.getInstance().LINES,)][0] is not None else "null") + unicode(LinesGraphicItem.item))
        LinesGraphicItem.item = LinesGraphicItem.item + 1 if LinesGraphicItem.item != 2147483647 else -2147483648
        self.points.init()
        self.pointTreeNodeVector = BasicArrayListD()
        self.fulcrumPoint = PointFactory.getInstance().createXY(0, 0)
    

    # throws Exception
    @java_hints(x="int", y="int")
    def translate(self, x, y):
        from ab.org.allbinary.graphics.j2me.workarea.tools.Points import Points
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        from ab.org.allbinary.graphics.pipeline.BasicGraphicsPipeline import BasicGraphicsPipeline
        StatusFactory.getInstance().setStatus("Translating: " + java_str(self.points.getPoints()))
        basicGraphicsPipeline = BasicGraphicsPipeline(self.points.getPoints())
        basicGraphicsPipeline.translate(x, y)
        self.points = Points()
        self.points.addPoints(basicGraphicsPipeline.getMatrix())
    

    @java_hints(theta="float")
    def setRotate(self, theta):
        while theta > 2 * math.pi:
            theta -= 2 * math.pi
        while theta < 0.0:
            theta += 2 * math.pi
        self.theta = theta
    

    @java_hints(theta="float")
    def addRotate(self, theta):
        self.setRotate(self.theta + theta)
    

    @java_hints(angle="float")
    def setAngle(self, angle):
        self.setRotate(math.radians(angle))
    

    @java_hints(angle="float")
    def addAngle(self, angle):
        self.setRotate(self.theta + math.radians(angle))
    

    def getTreeNode(self):
        return self.treeNode
    

    def getName(self):
        return LinesGraphicItem.NAME
    

    @staticmethod
    def getStaticName():
        return LinesGraphicItem.NAME
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(pointNodes="NodeList")
    def addPoint_j1_1(self, pointNodes):
        with self._lock:
            return LinesGraphicItem.__dict__["_addPoint_j1_1_unlocked"].__get__(self, LinesGraphicItem)(pointNodes)

    @java_hints(pointNodes="NodeList")
    def _addPoint_j1_1_unlocked(self, pointNodes):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.dom.DomHelper import DomHelper
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        list_ = DomHelper.getInstance().getWithoutTextNodes(pointNodes)
        xNode = DomHelper.getInstance().searchNodeList(PositionStrings.getInstance().X, list_)
        xTextNode = xNode.getFirstChild()
        xInteger = int(xTextNode.getNodeValue())
        yNode = DomHelper.getInstance().searchNodeList(PositionStrings.getInstance().Y, list_)
        yTextNode = yNode.getFirstChild()
        yInteger = int(yTextNode.getNodeValue())
        point = PointFactory.getInstance().createXY(int(xInteger), int(yInteger))
        (getattr(self, "addPoint_j1_2", self.addPoint) if type(self).__name__ == "LinesGraphicItem" else self.addPoint)(point)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(point="GPoint")
    def addPoint_j1_2(self, point):
        with self._lock:
            return LinesGraphicItem.__dict__["_addPoint_j1_2_unlocked"].__get__(self, LinesGraphicItem)(point)

    @java_hints(point="GPoint")
    def _addPoint_j1_2_unlocked(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        self.points.getPoints().add(point)
        self.logUtil.putF(unicode(point), self, "addPoint")
        self.pointTreeNodeVector.add(DefaultMutableTreeNode(unicode(point)))
        self.treeNode.add(self.pointTreeNodeVector.get((_jw if [_jw for _jw in (self.pointTreeNodeVector.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))

    def addPoint(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "NodeList" for base in type(args[0]).__mro__)):
            return LinesGraphicItem.__dict__["addPoint_j1_1"].__get__(self, LinesGraphicItem)(*args)
        if len(args) == 1:
            return LinesGraphicItem.__dict__["addPoint_j1_2"].__get__(self, LinesGraphicItem)(*args)
        implementation = LinesGraphicItem.__dict__.get("addPoint_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, LinesGraphicItem)(*args)
        return super(LinesGraphicItem, self).addPoint(*args)
    

    def removePoint(self):
        with self._lock:
            return LinesGraphicItem.__dict__["_removePoint_unlocked"].__get__(self, LinesGraphicItem)()

    def _removePoint_unlocked(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        point = None
        if self.points.getSize() > 0:
            lastPoint = self.points.getSize() - 1
            point = self.points.getPoints().removeAt(lastPoint)
            index = (_jw if [_jw for _jw in (self.pointTreeNodeVector.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if index > 0:
                self.treeNode.remove(self.pointTreeNodeVector.get(index))
                self.pointTreeNodeVector.remove(index)
        return point
    

    def isActive(self):
        return self.active
    

    def deactivate(self):
        self.active = False
    

    def activate(self):
        self.active = True
    

    # throws Exception
    @java_hints(list_="BasicArrayList")
    def duplicatePoints(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        size = list_.size()
        for index in range(0, size):
            point = list_.get(index)
            if point is not None:
                self.points.getPoints().add(PointFactory.getInstance().createXY(point.getX(), point.getY()))
                self.pointTreeNodeVector.add(DefaultMutableTreeNode(unicode(point)))
                self.treeNode.add(self.pointTreeNodeVector.get((_jw if [_jw for _jw in (self.pointTreeNodeVector.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
    

    # throws Exception
    def duplicate(self):
        linesGraphicItem = LinesGraphicItem()
        linesGraphicItem.duplicatePoints(self.points.getPoints())
        linesGraphicItem.deactivate()
        return linesGraphicItem
    

    def getAngle(self):
        return math.degrees(self.theta)
    

    @java_hints(point="GPoint")
    def setFulcrumPoint(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        self.fulcrumPoint = point
    

    @java_hints(g="Graphics", canvasAngle="float", dimension="IntegerDimension", x="int", y="int")
    def paint(self, g, canvasAngle, dimension, x, y):
        from ab.org.allbinary.graphics.j2me.workarea.tools.PointsUtil import PointsUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.j2me.workarea.canvas.IntegerDimension import IntegerDimension
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            graphics = g
            graphics.setColor(self.getColor())
            graphics.setStroke(BasicStroke(x))
            if java_predicate(self, "isActive") and self.currentMousePoint is not None:
                self.points.getPoints().add(self.currentMousePoint)
            tempPointVector = PointsUtil.getInstance().doTransforms(self.points.getPoints(), canvasAngle, PointFactory.getInstance().createXY(dimension.getWidth(), dimension.getHeight()))
            if java_predicate(self, "isActive") and self.currentMousePoint is not None:
                self.currentMousePoint = self.points.getPoints().removeAt(self.points.getSize() - 1)
            size = tempPointVector.size()
            firstPoint = None
            if size > 0:
                firstPoint = tempPointVector.get(0)
            for index in range(1, size):
                secondPoint = tempPointVector.get(index)
                graphics.drawLine((firstPoint.getX() * x) - (java_idiv(x, 4)), (firstPoint.getY() * y) - (java_idiv(y, 4)), (secondPoint.getX() * x) - (java_idiv(x, 4)), (secondPoint.getY() * y) - (java_idiv(y, 4)))
                firstPoint = secondPoint
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "mouseMoved", e)
    

    # throws Exception
    @java_hints(canvasDom="CanvasDom")
    def toDom(self, canvasDom):
        from ab.org.allbinary.graphics.j2me.workarea.tools.PointsDomUtil import PointsDomUtil
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
        from ab.org.w3c.dom.Node import Node
        return PointsDomUtil.getInstance().toDom(canvasDom, self.points.getPoints())
    

    def isValid(self):
        return java_predicate(self.points, "isValid")
    

    def getPointsInterface(self):
        return self.points
    

    @java_hints(points="Points")
    def setPointsInterface(self, points):
        self.points = points
    

    def getColor(self):
        return self.color
    

    @java_hints(color="Color")
    def setColor(self, color):
        self.color = color
    

    @java_hints(mouseEvent="MouseEvent", x="int", y="int")
    def mouseClicked(self, mouseEvent, x, y):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        try:
            mousePoint = PointFactory.getInstance().createXY(mouseEvent.getPoint().x, mouseEvent.getPoint().y)
            if (mouseEvent.getModifiers() & mouseEvent.BUTTON1_MASK) == mouseEvent.BUTTON1_MASK:
                point = PointFactory.getInstance().createXY(java_divide(mousePoint.getX(), x), java_divide(mousePoint.getY(), y))
                StatusFactory.getInstance().setStatus("Line Point Added: " + (_js if [_js for _js in (unicode(point),)][0] is not None else "null"))
                (getattr(self, "addPoint_j1_2", self.addPoint) if type(self).__name__ == "LinesGraphicItem" else self.addPoint)(point)
            elif (mouseEvent.getModifiers() & mouseEvent.BUTTON3_MASK) == mouseEvent.BUTTON3_MASK:
                StatusFactory.getInstance().setStatus("Line Point Removed")
                self.removePoint()
            self.currentMousePoint = mousePoint
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "mouseMoved", e)
    

    @java_hints(mouseEvent="MouseEvent")
    def mouseEntered(self, mouseEvent):
        pass
    

    @java_hints(mouseEvent="MouseEvent")
    def mouseExited(self, mouseEvent):
        pass
    

    @java_hints(mouseEvent="MouseEvent", xPixelsPerCell="int", yPixelsPerCell="int")
    def mousePressed(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        pass
    

    @java_hints(mouseEvent="MouseEvent", xPixelsPerCell="int", yPixelsPerCell="int")
    def mouseReleased(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        pass
    

    @java_hints(mouseEvent="MouseEvent", xPixelsPerCell="int", yPixelsPerCell="int")
    def mouseDragged(self, mouseEvent, xPixelsPerCell, yPixelsPerCell):
        pass
    

    @java_hints(mouseEvent="MouseEvent", x="int", y="int")
    def mouseMoved(self, mouseEvent, x, y):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        try:
            mousePoint = PointFactory.getInstance().createXY(mouseEvent.getPoint().x, mouseEvent.getPoint().y)
            point = PointFactory.getInstance().createXY(java_divide(mousePoint.getX(), x), java_divide(mousePoint.getY(), y))
            self.currentMousePoint = point
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "mouseMoved", e)
    

    @java_hints(keyEvent="KeyEvent")
    def keyPressed(self, keyEvent):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        try:
            keyCode = keyEvent.getKeyCode()
            if keyCode == keyEvent.VK_ESCAPE:
                StatusFactory.getInstance().setStatus("Deactivated")
                self.deactivate()
            elif keyCode == keyEvent.VK_UP:
                self.translate(0, -1)
            elif keyCode == keyEvent.VK_DOWN:
                self.translate(0, 1)
            elif keyCode == keyEvent.VK_LEFT:
                self.translate(-1, 0)
            elif keyCode == keyEvent.VK_RIGHT:
                self.translate(1, 0)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.gameInputStrings.KEY_PRESSED, e)
    

    @java_hints(keyEvent="KeyEvent")
    def keyReleased(self, keyEvent):
        pass
    

    @java_hints(keyEvent="KeyEvent")
    def keyTyped(self, keyEvent):
        pass
# from java.awt.Color import Color
# from java.awt.Graphics2D import Graphics2D
# from java.awt.BasicStroke import BasicStroke
# from java.awt.Graphics import Graphics
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.swing.tree.DefaultMutableTreeNode import DefaultMutableTreeNode
# from javax.swing.tree.MutableTreeNode import MutableTreeNode
# from org.allbinary.dom.DomHelper import DomHelper
# from org.allbinary.game.input.GameInputStrings import GameInputStrings
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.j2me.StatusFactory import StatusFactory
# from org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
# from org.allbinary.graphics.j2me.workarea.canvas.IntegerDimension import IntegerDimension
# from org.allbinary.graphics.pipeline.BasicGraphicsPipeline import BasicGraphicsPipeline
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from java.awt.event.KeyEvent import KeyEvent
# from java.awt.event.MouseEvent import MouseEvent


