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
# package org.allbinary.graphics.j2me.workarea.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class CanvasDom(object):
    FRAME = "frame"
    ROTATE = "rotate"
    SIZE = "size"
    X = "X"
    Y = "Y"
    ZOOM = "zoom"
    GRID = "grid"
    ENABLED = "enabled"
    POSSIBLE = "possible"
    GRAPHICITEMS = "graphicItems"
    REAL_SIZE = "realSize"

    def _init_fields(self):
        from ab.org.allbinary.graphics.GraphicsStrings import GraphicsStrings
        self.graphicsStrings = GraphicsStrings.getInstance()
        if "graphicItemHashMap" not in vars(self): self.graphicItemHashMap = None
        if "angle" not in vars(self): self.angle = 0.0
        if "dimension" not in vars(self): self.dimension = None
        if "grid" not in vars(self): self.grid = None

    def __init__(self, *args):
        if len(args) == 1:
            CanvasDom.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            CanvasDom._constructor1_1(self, *args)
        else:
            CanvasDom._constructor1_2(self, *args)
    

    @java_hints(canvasNode="Node")
    def _constructor1_1(self, canvasNode):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.Grid import Grid
        from ab.org.allbinary.graphics.j2me.workarea.canvas.IntegerDimension import IntegerDimension
        from ab.org.allbinary.dom.DomHelper import DomHelper
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemFactory import GraphicItemFactory
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.w3c.dom.Node import Node
        CanvasDom._init_fields(self)
        self.grid = Grid()
        setattr(self.grid, "grid", PointFactory.getInstance().createXY(0, 0))
        self.dimension = IntegerDimension(0, 0)
        name = canvasNode.getNodeName()
        if java_compare_to(name, CanvasDom.FRAME) == 0:
            self.graphicItemHashMap = StdUtil.getInstance().createHashMap()
            angleNode = DomHelper.getInstance().searchNodeList(CanvasDom.ROTATE, canvasNode.getChildNodes())
            angleTextNode = angleNode.getFirstChild()
            angle = float(float(angleTextNode.getNodeValue()))
            self.setAngle(angle)
            sizeNode = DomHelper.getInstance().searchNodeList(CanvasDom.SIZE, canvasNode.getChildNodes())
            xNode = DomHelper.getInstance().searchNodeList(CanvasDom.X, sizeNode.getChildNodes())
            xTextNode = xNode.getFirstChild()
            x = int(int(xTextNode.getNodeValue()))
            yNode = DomHelper.getInstance().searchNodeList(CanvasDom.Y, sizeNode.getChildNodes())
            yTextNode = yNode.getFirstChild()
            y = int(int(yTextNode.getNodeValue()))
            self.setWorkArea(x, y)
            zoomNode = DomHelper.getInstance().searchNodeList(CanvasDom.ZOOM, canvasNode.getChildNodes())
            zoomTextNode = zoomNode.getFirstChild()
            self.grid.setZoom(int(int(zoomTextNode.getNodeValue())))
            gridNode = DomHelper.getInstance().searchNodeList(CanvasDom.GRID, canvasNode.getChildNodes())
            gridSizeNode = DomHelper.getInstance().searchNodeList(CanvasDom.SIZE, gridNode.getChildNodes())
            gridXNode = DomHelper.getInstance().searchNodeList(CanvasDom.X, gridSizeNode.getChildNodes())
            gridXTextNode = gridXNode.getFirstChild()
            gridX = int(int(gridXTextNode.getNodeValue()))
            gridYNode = DomHelper.getInstance().searchNodeList(CanvasDom.Y, gridSizeNode.getChildNodes())
            gridYTextNode = gridYNode.getFirstChild()
            gridY = int(int(gridYTextNode.getNodeValue()))
            self.setGrid(gridX, gridY)
            enableNode = DomHelper.getInstance().searchNodeList(CanvasDom.ENABLED, gridNode.getChildNodes())
            enableTextNode = enableNode.getFirstChild()
            self.grid.showGrid(enableTextNode.getNodeValue())
            possibleNode = DomHelper.getInstance().searchNodeList(CanvasDom.POSSIBLE, gridNode.getChildNodes())
            possibleTextNode = possibleNode.getFirstChild()
            setattr(self.grid, "isGridPossible_field", possibleTextNode.getNodeValue())
            graphicItemNodeList = DomHelper.getInstance().getChildrenWithoutTextNodes(CanvasDom.GRAPHICITEMS, canvasNode.getChildNodes())
            if graphicItemNodeList is not None:
                self.graphicItemHashMap = GraphicItemFactory.getInstance().getInstance(graphicItemNodeList)
        else:
            raise Exception("Frame Element Not Found but Found: " + (name if name is not None else "null"))
    

    @java_hints(canvasJPanel="CanvasJPanel")
    def _constructor1_2(self, canvasJPanel):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.Grid import Grid
        CanvasDom._init_fields(self)
        self.angle = canvasJPanel.getAngle()
        self.graphicItemHashMap = canvasJPanel.getGraphicItemHashMap()
        self.dimension = canvasJPanel.getCanvasDimension()
        self.grid = Grid(canvasJPanel.getGrid())
        self.angle = canvasJPanel.getAngle()
    

    def getAngle(self):
        return self.angle
    

    def getGraphicItemHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.graphicItemHashMap
    

    @java_hints(angle="float")
    def setAngle(self, angle):
        self.angle = angle
    

    # throws Exception
    @java_hints(x="int", y="int")
    def setWorkArea(self, x, y):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.IntegerDimension import IntegerDimension
        self.setDimension(IntegerDimension(x, y))
    

    # throws Exception
    @java_hints(gridX="int", gridY="int")
    def setGrid(self, gridX, gridY):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        setattr(self.grid, "grid", PointFactory.getInstance().createXY(gridX, gridY))
    

    @java_hints(point="GPoint", pointName="str")
    def getPointNode(self, point, pointName):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanel import WorkAreaJPanel
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.Document import Document
        document = WorkAreaJPanel.getDocument()
        pointNode = document.createElement(pointName)
        xNode = document.createElement(CanvasDom.X)
        xTextNode = document.createTextNode(java_str(point.getX()))
        xNode.appendChild(xTextNode)
        yNode = document.createElement(CanvasDom.Y)
        yTextNode = document.createTextNode(java_str(point.getY()))
        yNode.appendChild(yTextNode)
        pointNode.appendChild(xNode)
        pointNode.appendChild(yNode)
        return pointNode
    

    # throws Exception
    def toDom(self):
        from ab.org.allbinary.animation.vector.VectorCenterGenerator import VectorCenterGenerator
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanel import WorkAreaJPanel
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.LinesGraphicItem import LinesGraphicItem
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.Document import Document
        document = WorkAreaJPanel.getDocument()
        frameNode = document.createElement(CanvasDom.FRAME)
        angleNode = document.createElement(CanvasDom.ROTATE)
        angleTextNode = document.createTextNode(unicode(float(self.getAngle())))
        angleNode.appendChild(angleTextNode)
        sizeNode = self.getPointNode(PointFactory.getInstance().createXY(self.getDimension().getWidth(), self.getDimension().getHeight()), CanvasDom.SIZE)
        zoomNode = document.createElement(CanvasDom.ZOOM)
        zoomTextNode = document.createTextNode(unicode(int(self.getGrid().getZoom())))
        zoomNode.appendChild(zoomTextNode)
        gridNode = document.createElement(CanvasDom.GRID)
        gridSizeNode = self.getPointNode(self.getGrid().grid, CanvasDom.SIZE)
        gridNode.appendChild(gridSizeNode)
        enableNode = document.createElement(CanvasDom.ENABLED)
        enableTextNode = document.createTextNode(unicode(java_predicate(self.getGrid(), "isGridOn")))
        enableNode.appendChild(enableTextNode)
        gridNode.appendChild(enableNode)
        possibleNode = document.createElement(CanvasDom.POSSIBLE)
        possibleTextNode = document.createTextNode(unicode(java_predicate(self.getGrid(), "isGridPossible")))
        possibleNode.appendChild(possibleTextNode)
        gridNode.appendChild(possibleNode)
        realSizeNode = document.createElement(CanvasDom.REAL_SIZE)
        vectorCenterGenerator = VectorCenterGenerator()
        vectorCenterGenerator.calculate(self.getGraphicItemHashMap())
        widthNode = document.createElement(self.graphicsStrings.WIDTH)
        widthTextNode = document.createTextNode(java_str(vectorCenterGenerator.getWidth()))
        widthNode.appendChild(widthTextNode)
        realSizeNode.appendChild(widthNode)
        heightNode = document.createElement(self.graphicsStrings.HEIGHT)
        heightTextNode = document.createTextNode(java_str(vectorCenterGenerator.getHeight()))
        heightNode.appendChild(heightTextNode)
        realSizeNode.appendChild(heightNode)
        frameNode.appendChild(angleNode)
        frameNode.appendChild(sizeNode)
        frameNode.appendChild(zoomNode)
        frameNode.appendChild(gridNode)
        frameNode.appendChild(realSizeNode)
        graphicItemNode = document.createElement(CanvasDom.GRAPHICITEMS)
        graphicItemArray = self.getGraphicItemHashMap().keySet().toArray()
        size = len(graphicItemArray)
        for index in range(0, size):
            item = self.graphicItemHashMap.get(graphicItemArray[index])
            if item.getName() == LinesGraphicItem.getStaticName():
                if java_predicate(item, "isValid"):
                    graphicItemNode.appendChild(item.toDom(self))
        frameNode.appendChild(graphicItemNode)
        return frameNode
    

    def getDimension(self):
        return self.dimension
    

    @java_hints(dimension="IntegerDimension")
    def setDimension(self, dimension):
        self.dimension = dimension
    

    def getGrid(self):
        return self.grid
# from java.util.HashMap import HashMap
# from org.allbinary.animation.vector.VectorCenterGenerator import VectorCenterGenerator
# from org.allbinary.dom.DomHelper import DomHelper
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.GraphicsStrings import GraphicsStrings
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.j2me.workarea.WorkAreaJPanel import WorkAreaJPanel
# from org.allbinary.graphics.j2me.workarea.tools.GraphicItemFactory import GraphicItemFactory
# from org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
# from org.allbinary.graphics.j2me.workarea.tools.LinesGraphicItem import LinesGraphicItem
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.w3c.dom.Node import Node
# from org.w3c.dom.Document import Document


