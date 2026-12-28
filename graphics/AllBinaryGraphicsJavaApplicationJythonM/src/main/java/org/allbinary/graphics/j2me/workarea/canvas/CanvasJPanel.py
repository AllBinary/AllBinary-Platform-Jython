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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventListener import MyGraphicItemEventListener
# from java.awt.event.KeyListener import KeyListener
# from java.awt.event.MouseListener import MouseListener
# from java.awt.event.MouseMotionListener import MouseMotionListener
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class CanvasJPanel(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JPanel, MouseListener, MouseMotionListener, KeyListener, MyGraphicItemEventListener))
    frame = 0
    gridColor = None
    backgroundColor = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("guiLog", None)
        vars(self).setdefault("gameInputStrings", None)
        vars(self).setdefault("selectedTool", None)
        vars(self).setdefault("graphicItemHashMap", None)
        vars(self).setdefault("canvasDimension", None)
        vars(self).setdefault("angle", 0.0)
        vars(self).setdefault("canvasTreeNode", None)
        vars(self).setdefault("frameLabel", None)
        vars(self).setdefault("workAreaJTreeJPanel", None)
        vars(self).setdefault("grid", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameInputStrings import GameInputStrings
        from ab.org.allbinary.logic.communication.log.GuiLog import GuiLog
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.guiLog = GuiLog.getInstance()
        self.gameInputStrings = GameInputStrings.getInstance()
        self.selectedTool = None
        if "graphicItemHashMap" not in vars(self): self.graphicItemHashMap = None
        if "canvasDimension" not in vars(self): self.canvasDimension = None
        self.angle = 0.0
        if "canvasTreeNode" not in vars(self): self.canvasTreeNode = None
        if "frameLabel" not in vars(self): self.frameLabel = None
        if "workAreaJTreeJPanel" not in vars(self): self.workAreaJTreeJPanel = None
        if "grid" not in vars(self): self.grid = None

    def __init__(self, *args):
        if len(args) == 4:
            CanvasJPanel._constructor4(self, *args)
        elif len(args) == 3:
            CanvasJPanel._constructor3(self, *args)
    

    @java_hints(workAreaJTreeJPanel="WorkAreaJTreeJPanel", dimension="Dimension", x="int", y="int")
    def _constructor4(self, workAreaJTreeJPanel, dimension, x, y):
        CanvasJPanel._java_defaults(self)
        from ab.org.allbinary.graphics.j2me.workarea.canvas.Grid import Grid
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJTreeJPanel import WorkAreaJTreeJPanel
        from ab.org.allbinary.log.LOGGING import LOGGING
        super(CanvasJPanel, self).__init__()
        CanvasJPanel._init_fields(self)
        self.grid = Grid()
        try:
            self.workAreaJTreeJPanel = workAreaJTreeJPanel
            self.initComponents()
            self.initMyComponents()
            self.setSize(dimension)
            self.setCanvasSize(x, y)
        except Exception as e:
            if LOGGING.contains(LOGGING.GRAPHICSCREATION):
                (getattr(self.guiLog, "put_j4_1", self.guiLog.put) if type(self.guiLog).__name__ == "GuiLog" else self.guiLog.put)("Constructor Error", self, "contructor", e)
    

    @java_hints(workAreaJTreeJPanel="WorkAreaJTreeJPanel", dimension="Dimension", canvasDom="CanvasDom")
    def _constructor3(self, workAreaJTreeJPanel, dimension, canvasDom):
        CanvasJPanel._java_defaults(self)
        from ab.org.allbinary.graphics.j2me.workarea.canvas.Grid import Grid
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJTreeJPanel import WorkAreaJTreeJPanel
        from ab.org.allbinary.log.LOGGING import LOGGING
        super(CanvasJPanel, self).__init__()
        CanvasJPanel._init_fields(self)
        self.grid = Grid(canvasDom.getGrid())
        try:
            self.workAreaJTreeJPanel = workAreaJTreeJPanel
            self.initComponents()
            self.initMyComponents()
            self.setSize(dimension)
            self.setCanvasSize(canvasDom.getDimension().getWidth(), canvasDom.getDimension().getHeight())
            self.graphicItemHashMap = canvasDom.getGraphicItemHashMap()
            graphicItemArray = self.graphicItemHashMap.keySet().toArray()
            size = len(graphicItemArray)
            for index in range(0, size):
                graphicItemTreeNode = graphicItemArray[index]
                self.canvasTreeNode.add(graphicItemTreeNode)
            self.repaint()
            self.setAngle(canvasDom.getAngle())
            self.workAreaJTreeJPanel.updateTree()
            self.workAreaJTreeJPanel.expand()
            self.workAreaJTreeJPanel.repaint()
        except Exception as e:
            if LOGGING.contains(LOGGING.GRAPHICSCREATION):
                (getattr(self.guiLog, "put_j4_1", self.guiLog.put) if type(self.guiLog).__name__ == "GuiLog" else self.guiLog.put)("Constructor Error", self, "contructor", e)
    

    # throws Exception
    def initMyComponents(self):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasTreeLabel import CanvasTreeLabel
        from ab.org.allbinary.graphics.j2me.workarea.canvas.IntegerDimension import IntegerDimension
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventService import MyGraphicItemEventService
        from ab.org.allbinary.logic.StdUtil import StdUtil
        self.frameLabel = CanvasTreeLabel("FrameLabel" + (_js if [_js for _js in (unicode(int(CanvasJPanel.frame)),)][0] is not None else "null"))
        self.canvasTreeNode = DefaultMutableTreeNode(self.frameLabel)
        CanvasJPanel.frame = CanvasJPanel.frame + 1 if CanvasJPanel.frame != 2147483647 else -2147483648
        self.workAreaJTreeJPanel.add(self.getTreeNode())
        self.graphicItemHashMap = StdUtil.getInstance().createHashMap()
        setattr(self.grid, "grid", PointFactory.getInstance().createXY(0, 0))
        self.setCanvasDimension(IntegerDimension(0, 0))
        self.selectedTool = None
        self.addKeyListener(self)
        self.addMouseListener(self)
        self.addMouseMotionListener(self)
        MyGraphicItemEventService.addListener(self)
    

    def getTreeNode(self):
        return self.canvasTreeNode
    

    def initComponents(self):
        self.setLayout(GridLayout(1, 1))
    

    # throws Exception
    @java_hints(x="int", y="int")
    def setCanvasSize(self, x, y):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.IntegerDimension import IntegerDimension
        from ab.org.allbinary.graphics.j2me.GraphicsException import GraphicsException
        self.grid.isGridPossible_field = True
        if x <= 0:
            self.grid.isGridPossible_field = False
            raise GraphicsException("X Size Error: " + unicode(x), self, "setWorkAreaSize")
        if y <= 0:
            self.grid.isGridPossible_field = False
            raise GraphicsException("Y Size Error: " + unicode(y), self, "setWorkAreaSize")
        if x > self.getWidth():
            self.grid.isGridPossible_field = False
        if y > self.getHeight():
            self.grid.isGridPossible_field = False
        self.setCanvasDimension(IntegerDimension(x, y))
        self.grid.isChanged = True
    

    @java_hints(point="GPoint")
    def setGrid_j1(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        self.setGrid(point.getX(), point.getY())
    

    @java_hints(xSize="int", ySize="int")
    def setGrid_j2(self, xSize, ySize):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.j2me.GraphicsException import GraphicsException
        try:
            if xSize >= java_divide(self.getCanvasDimension().getWidth(), 2) or xSize < 1:
                raise GraphicsException("X Size Error: " + unicode(xSize) + " WorkArea X: " + java_str(self.getCanvasDimension().getWidth()), self, "setGrid")
            if ySize >= java_divide(self.getCanvasDimension().getHeight(), 2) or ySize < 1:
                raise GraphicsException("Y Size Error" + unicode(ySize) + " WorkArea Y: " + java_str(self.getCanvasDimension().getHeight()), self, "setGrid")
            setattr(self.grid, "grid", PointFactory.getInstance().createXY(xSize, ySize))
            self.grid.isChanged = True
        except Exception as e:
            pass

    def setGrid(self, *args):
        implementation = CanvasJPanel.__dict__.get("setGrid_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, CanvasJPanel)(*args)
        return super(CanvasJPanel, self).setGrid(*args)
    

    # throws Exception
    def setDefaultGrid(self):
        xPixelsPerWorkAreaPixel = java_divide(self.getWidth(), self.getCanvasDimension().getWidth())
        yPixelsPerWorkAreaPixel = java_divide(self.getHeight(), self.getCanvasDimension().getHeight())
        self.setGrid(1, 1)
        self.grid.isChanged = True
    

    def getAngle(self):
        return self.angle
    

    @java_hints(angle="float")
    def setAngle(self, angle):
        self.angle = angle
    

    @java_hints(angle="float")
    def addAngle(self, angle):
        self.setAngle(self.angle + angle)
    

    def explodeAll(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemFactory import GraphicItemFactory
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.LinesGraphicItem import LinesGraphicItem
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        newPoints = BasicArrayListD()
        graphicItemArray = self.getGraphicItemHashMap().keySet().toArray()
        size = len(graphicItemArray)
        for index in range(0, size):
            graphicItemNode = graphicItemArray[index]
            graphicItem = self.getGraphicItemHashMap().get(graphicItemNode)
            if graphicItem.getName() == LinesGraphicItem.getStaticName():
                while graphicItem.getPointsInterface().getSize() > 2:
                    newGraphicItem = GraphicItemFactory.getInstance().getInstance(graphicItem.getName()).getInstance(self)
                    pointOne = GPoint.getInstance(graphicItem.removePoint())
                    pointTwo = GPoint.getInstance(graphicItem.removePoint())
                    if pointOne is not None and pointTwo is not None:
                        newGraphicItem.addPoint(pointOne)
                        newGraphicItem.addPoint(pointTwo)
                    newPoints.add(newGraphicItem)
        size2 = newPoints.size()
        for index in range(0, size2):
            newGraphicItem = newPoints.get(index)
            self.canvasTreeNode.add(newGraphicItem.getTreeNode())
            self.getGraphicItemHashMap().put(newGraphicItem.getTreeNode(), newGraphicItem)
        self.workAreaJTreeJPanel.updateTree()
        self.workAreaJTreeJPanel.expand()
        self.workAreaJTreeJPanel.repaint()
    

    # throws Exception
    @java_hints(howMuch="int", explosionType="int")
    def explode(self, howMuch, explosionType):
        from ab.org.allbinary.animation.VectorExplosionGenerator import VectorExplosionGenerator
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.Points import Points
        from ab.org.allbinary.graphics.pipeline.RandomRotationFactory import RandomRotationFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        graphicItemArray = self.getGraphicItemHashMap().keySet().toArray()
        size = len(graphicItemArray)
        for index in range(0, size):
            item = self.getGraphicItemHashMap().get(graphicItemArray[index])
            basicArrayList = VectorExplosionGenerator.getInstance().createList(item.getPointsInterface().getPoints(), howMuch, VectorExplosionGenerator.getInstance().RANDOM)
            newPoints = Points()
            newPoints.addPoints(basicArrayList)
            item.setPointsInterface(newPoints)
            angleDelta = RandomRotationFactory.getInstance().getNextRandomAngle(howMuch)
            item.setAngle(float(angleDelta))
        self.repaint()
    

    # throws Exception
    def mirror(self):
        from ab.org.allbinary.animation.VectorMirrorGenerator import VectorMirrorGenerator
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.Points import Points
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        width = self.getCanvasDimension().getWidth()
        graphicItemArray = self.getGraphicItemHashMap().keySet().toArray()
        size = len(graphicItemArray)
        for index in range(0, size):
            item = self.getGraphicItemHashMap().get(graphicItemArray[index])
            basicArrayList = VectorMirrorGenerator.getInstance().getInstance(item.getPointsInterface().getPoints(), width)
            newPoints = Points()
            newPoints.addPoints(basicArrayList)
            item.setPointsInterface(newPoints)
        self.repaint()
    

    # throws Exception
    def center(self):
        from ab.org.allbinary.animation.vector.VectorCenterGenerator import VectorCenterGenerator
        VectorCenterGenerator().transform(self.getGraphicItemHashMap())
        self.repaint()
    

    def setNewTool(self):
        from ab.org.allbinary.graphics.j2me.GraphicsException import GraphicsException
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        from ab.org.allbinary.graphics.j2me.workarea.tools.ToolFactory import ToolFactory
        try:
            StatusFactory.getInstance().setStatus("Tool Selected")
            self.selectedTool = ToolFactory.getInstance().getSelectedToolFactory().getInstance(self)
            newNode = self.selectedTool.getTreeNode()
            self.getGraphicItemHashMap().put(newNode, self.selectedTool)
            self.canvasTreeNode.add(newNode)
            if self.getSelectedTool() is None:
                raise GraphicsException("No Tool Selected", self, "setSelectedTool")
        except Exception as e:
            pass
    

    # throws Exception
    @java_hints(graphicItem="GraphicItemInterface")
    def duplicateGraphicItem(self, graphicItem):
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        graphicItemClone = graphicItem.duplicate()
        self.getGraphicItemHashMap().put(graphicItemClone.getTreeNode(), graphicItemClone)
        self.canvasTreeNode.add(graphicItemClone.getTreeNode())
    

    # throws Exception
    @java_hints(hashMap="HashMap")
    def duplicateGraphicItemHashMap(self, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        mutableTreeNodeArray = hashMap.keySet().toArray()
        size = len(mutableTreeNodeArray)
        for index in range(0, size):
            treeNode = mutableTreeNodeArray[index]
            graphicItem = hashMap.get(treeNode)
            self.duplicateGraphicItem(graphicItem)
    

    def getGraphicItemHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.graphicItemHashMap
    

    def getXPixelsPerWorkAreaPixel(self):
        x = java_divide(self.getGrid().grid.getX() * (self.getWidth() - 10), self.getCanvasDimension().getWidth())
        if self.getGrid().getZoom() == 1:
            return 1
        else:
            return x
    

    def getYPixelsPerWorkAreaPixel(self):
        y = java_divide(self.getGrid().grid.getY() * (self.getHeight() - 10), self.getCanvasDimension().getHeight())
        if self.getGrid().getZoom() == 1:
            return 1
        else:
            return y
    

    def getSelectedTool(self):
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        return self.selectedTool
    

    @java_hints(graphics="Graphics")
    def drawItems(self, graphics):
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        angleDouble = float(self.angle)
        graphicItemArray = self.getGraphicItemHashMap().keySet().toArray()
        size = len(graphicItemArray)
        for index in range(0, size):
            item = self.getGraphicItemHashMap().get(graphicItemArray[index])
            item.paint(graphics, angleDouble, self.getCanvasDimension(), self.getXPixelsPerWorkAreaPixel(), self.getYPixelsPerWorkAreaPixel())
    

    @java_hints(graphics="Graphics")
    def drawGrid(self, graphics):
        xAdjust = java_divide((self.getWidth() % self.getXPixelsPerWorkAreaPixel()), 2)
        yAdjust = java_divide((self.getHeight() % self.getYPixelsPerWorkAreaPixel()), 2)
        xLeft = xAdjust
        yUpper = yAdjust
        xRight = self.getWidth() - xAdjust
        yLower = self.getHeight() - yAdjust
        graphics.setColor(CanvasJPanel.gridColor)
        value = yAdjust
        while value <= self.getHeight() - yAdjust:
            graphics.drawLine(xLeft, value, xRight, value)
            value += self.getYPixelsPerWorkAreaPixel()
        value = xAdjust
        while value <= self.getWidth() - xAdjust:
            graphics.drawLine(value, yUpper, value, yLower)
            value += self.getYPixelsPerWorkAreaPixel()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        try:
            if self.getGrid().isChanged:
                graphics.setColor(CanvasJPanel.backgroundColor)
                graphics.fillRect(0, 0, self.getWidth(), self.getHeight())
                if self.getGrid().getZoom() > 2 and self.getGrid().isGridOn_field and self.getGrid().isGridPossible_field:
                    self.setDefaultGrid()
                    self.drawGrid(graphics)
                self.drawItems(graphics)
                graphics.drawString(unicode(float(self.getAngle())), self.getWidth() - 75, self.getHeight() - 15)
                self.grid.isChanged = False
        except Exception as e:
            pass
    

    def repaint(self):
        if self.grid is not None:
            self.grid.isChanged = True
        java_super_call(super(CanvasJPanel, self), "repaint")
    

    # throws Exception
    def toDom(self):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
        from ab.org.w3c.dom.Node import Node
        return CanvasDom(self).toDom()
    

    def changed(self):
        self.grid.isChanged = True
    

    @java_hints(mouseEvent="MouseEvent")
    def mouseClicked(self, mouseEvent):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.MouseStrings import MouseStrings
        StatusFactory.getInstance().setStatusNoLog((_js if [_js for _js in (MouseStrings.getInstance().MOUSE_CLICKED_LABEL,)][0] is not None else "null") + (_js if [_js for _js in (self.logMouseEvent(mouseEvent),)][0] is not None else "null"))
        if self.getSelectedTool() is not None and java_predicate(self.getSelectedTool(), "isActive"):
            graphicItem = self.getSelectedTool()
            graphicItem.mouseClicked(mouseEvent, self.getXPixelsPerWorkAreaPixel(), self.getYPixelsPerWorkAreaPixel())
        else:
            self.setNewTool()
            graphicItem = self.getSelectedTool()
            if graphicItem is not None:
                graphicItem.mouseClicked(mouseEvent, self.getXPixelsPerWorkAreaPixel(), self.getYPixelsPerWorkAreaPixel())
        self.grid.isChanged = True
        self.repaint()
        self.workAreaJTreeJPanel.updateTree()
        self.workAreaJTreeJPanel.expand()
        self.workAreaJTreeJPanel.repaint()
    

    @java_hints(mouseEvent="MouseEvent")
    def mouseEntered(self, mouseEvent):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        StatusFactory.getInstance().setStatusNoLog(self.logMouseEvent(mouseEvent))
    

    @java_hints(mouseEvent="MouseEvent")
    def mouseExited(self, mouseEvent):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        StatusFactory.getInstance().setStatusNoLog(self.logMouseEvent(mouseEvent))
    

    @java_hints(mouseEvent="MouseEvent")
    def mousePressed(self, mouseEvent):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.MouseStrings import MouseStrings
        StatusFactory.getInstance().setStatusNoLog((_js if [_js for _js in (MouseStrings.getInstance().MOUSE_PRESSED_LABEL,)][0] is not None else "null") + (_js if [_js for _js in (self.logMouseEvent(mouseEvent),)][0] is not None else "null"))
        if self.getSelectedTool() is not None:
            graphicItem = self.getSelectedTool()
            graphicItem.mousePressed(mouseEvent, self.getXPixelsPerWorkAreaPixel(), self.getYPixelsPerWorkAreaPixel())
        self.requestFocus()
        self.grid.isChanged = True
        self.repaint()
    

    @java_hints(mouseEvent="MouseEvent")
    def mouseReleased(self, mouseEvent):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.MouseStrings import MouseStrings
        StatusFactory.getInstance().setStatusNoLog((_js if [_js for _js in (MouseStrings.getInstance().MOUSE_RELEASED_LABEL,)][0] is not None else "null") + (_js if [_js for _js in (self.logMouseEvent(mouseEvent),)][0] is not None else "null"))
        graphicItem = self.getSelectedTool()
        if graphicItem is not None:
            graphicItem.mouseReleased(mouseEvent, self.getXPixelsPerWorkAreaPixel(), self.getYPixelsPerWorkAreaPixel())
        self.requestFocus()
        self.grid.isChanged = True
        self.repaint()
    

    @java_hints(mouseEvent="MouseEvent")
    def mouseDragged(self, mouseEvent):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.MouseStrings import MouseStrings
        StatusFactory.getInstance().setStatusNoLog((_js if [_js for _js in (MouseStrings.getInstance().MOUSE_DRAGGED_LABEL,)][0] is not None else "null") + (_js if [_js for _js in (self.logMouseEvent(mouseEvent),)][0] is not None else "null"))
        graphicItem = self.getSelectedTool()
        if graphicItem is not None:
            graphicItem.mouseDragged(mouseEvent, self.getXPixelsPerWorkAreaPixel(), self.getYPixelsPerWorkAreaPixel())
        self.requestFocus()
        self.grid.isChanged = True
        self.repaint()
    

    @java_hints(mouseEvent="MouseEvent")
    def mouseMoved(self, mouseEvent):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.MouseStrings import MouseStrings
        StatusFactory.getInstance().setStatusNoLog((_js if [_js for _js in (MouseStrings.getInstance().MOUSE_MOVED_LABEL,)][0] is not None else "null") + (_js if [_js for _js in (self.logMouseEvent(mouseEvent),)][0] is not None else "null"))
        if self.getSelectedTool() is not None and java_predicate(self.getSelectedTool(), "isActive"):
            graphicItem = self.getSelectedTool()
            graphicItem.mouseMoved(mouseEvent, self.getXPixelsPerWorkAreaPixel(), self.getYPixelsPerWorkAreaPixel())
        self.requestFocus()
        self.grid.isChanged = True
        self.repaint()
    

    @java_hints(mouseEvent="MouseEvent")
    def logMouseEvent(self, mouseEvent):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append(PositionStrings.getInstance().X_LABEL)
        stringBuffer.appendint(int(java_divide(mouseEvent.getX(), self.getXPixelsPerWorkAreaPixel())))
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(PositionStrings.getInstance().Y_LABEL)
        stringBuffer.appendint(int(java_divide(mouseEvent.getY(), self.getYPixelsPerWorkAreaPixel())))
        return unicode(stringBuffer)
    

    @java_hints(keyEvent="KeyEvent")
    def keyPressed(self, keyEvent):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        StatusFactory.getInstance().setStatus("Key Pressed")
        try:
            graphicItemArray = self.graphicItemHashMap.keySet().toArray()
            size = len(graphicItemArray)
            for index in range(0, size):
                graphicItemInterface = self.graphicItemHashMap.get(graphicItemArray[index])
                keyCode = keyEvent.getKeyCode()
                if java_predicate(graphicItemInterface, "isActive"):
                    if keyCode == keyEvent.VK_UP:
                        graphicItemInterface.translate(0, -1)
                    elif keyCode == keyEvent.VK_DOWN:
                        graphicItemInterface.translate(0, 1)
                    elif keyCode == keyEvent.VK_LEFT:
                        graphicItemInterface.translate(-1, 0)
                    elif keyCode == keyEvent.VK_RIGHT:
                        graphicItemInterface.translate(1, 0)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, self.gameInputStrings.KEY_PRESSED, e)
        if self.getSelectedTool() is not None and java_predicate(self.getSelectedTool(), "isActive"):
            StatusFactory.getInstance().setStatus("Key Pressed for Tool")
            graphicItem = self.getSelectedTool()
            graphicItem.keyPressed(keyEvent)
        else:
            self.setNewTool()
        self.grid.isChanged = True
        self.repaint()
    

    @java_hints(keyEvent="KeyEvent")
    def keyReleased(self, keyEvent):
        pass
    

    @java_hints(keyEvent="KeyEvent")
    def keyTyped(self, keyEvent):
        pass
    

    @java_hints(evt="MyGraphicItemEvent")
    def delete(self, evt):
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
        self.getGraphicItemHashMap().remove(evt.getTreeNode())
        self.workAreaJTreeJPanel.updateTree()
        self.workAreaJTreeJPanel.expand()
        self.workAreaJTreeJPanel.repaint()
    

    @java_hints(evt="MyGraphicItemEvent")
    def deselect(self, evt):
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
        graphicItemInterface = self.getGraphicItemHashMap().get(evt.getTreeNode())
        if graphicItemInterface is not None:
            graphicItemInterface.setColor(Color.WHITE)
            graphicItemInterface.deactivate()
            self.workAreaJTreeJPanel.repaint()
    

    @java_hints(evt="MyGraphicItemEvent")
    def highlight(self, evt):
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
        graphicItemInterface = self.getGraphicItemHashMap().get(evt.getTreeNode())
        if graphicItemInterface is not None:
            graphicItemInterface.setColor(Color.YELLOW)
            graphicItemInterface.activate()
            self.workAreaJTreeJPanel.repaint()
    

    # throws Exception
    def duplicate_j0(self):
        newCanvasJPanel = CanvasJPanel(self.workAreaJTreeJPanel, self.getSize(), self.getCanvasDimension().getWidth(), self.getCanvasDimension().getHeight())
        newCanvasJPanel.setGrid(self.getGrid().getGrid())
        newCanvasJPanel.setAngle(self.getAngle())
        newCanvasJPanel.duplicateGraphicItemHashMap(self.getGraphicItemHashMap())
        self.workAreaJTreeJPanel.updateTree()
        self.workAreaJTreeJPanel.expand()
        self.workAreaJTreeJPanel.repaint()
        return newCanvasJPanel
    

    # throws Exception
    @java_hints(event="MyGraphicItemEvent")
    def duplicate_j1(self, event):
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
        treeNode = event.getTreeNode()
        graphicItem = self.getGraphicItemHashMap().get(treeNode)
        if graphicItem is not None:
            self.duplicateGraphicItem(graphicItem)
            self.workAreaJTreeJPanel.updateTree()
            self.workAreaJTreeJPanel.expand()
            self.workAreaJTreeJPanel.repaint()

    def duplicate(self, *args):
        implementation = CanvasJPanel.__dict__.get("duplicate_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, CanvasJPanel)(*args)
        return super(CanvasJPanel, self).duplicate(*args)
    

    @java_hints(event="MyGraphicItemEvent")
    def rotate(self, event):
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
        treeNode = event.getTreeNode()
        graphicItem = self.getGraphicItemHashMap().get(treeNode)
        if graphicItem is not None:
            graphicItem.addAngle(event.getAngle())
    

    def getCanvasDimension(self):
        return self.canvasDimension
    

    @java_hints(canvasDimension="IntegerDimension")
    def setCanvasDimension(self, canvasDimension):
        self.canvasDimension = canvasDimension
    

    def getGrid(self):
        return self.grid
# from java.awt.Color import Color
# from java.awt.Dimension import Dimension
# from java.awt.Graphics import Graphics
# from java.util.HashMap import HashMap
# from javax.swing.tree.DefaultMutableTreeNode import DefaultMutableTreeNode
# from javax.swing.tree.MutableTreeNode import MutableTreeNode
# from org.allbinary.animation.VectorExplosionGenerator import VectorExplosionGenerator
# from org.allbinary.animation.VectorMirrorGenerator import VectorMirrorGenerator
# from org.allbinary.animation.vector.VectorCenterGenerator import VectorCenterGenerator
# from org.allbinary.game.input.GameInputStrings import GameInputStrings
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.j2me.GraphicsException import GraphicsException
# from org.allbinary.graphics.j2me.StatusFactory import StatusFactory
# from org.allbinary.graphics.j2me.workarea.WorkAreaJTreeJPanel import WorkAreaJTreeJPanel
# from org.allbinary.graphics.j2me.workarea.tools.GraphicItemFactory import GraphicItemFactory
# from org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
# from org.allbinary.graphics.j2me.workarea.tools.LinesGraphicItem import LinesGraphicItem
# from org.allbinary.graphics.j2me.workarea.tools.MouseStrings import MouseStrings
# from org.allbinary.graphics.j2me.workarea.tools.Points import Points
# from org.allbinary.graphics.j2me.workarea.tools.ToolFactory import ToolFactory
# from org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
# from org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventService import MyGraphicItemEventService
# from org.allbinary.graphics.pipeline.RandomRotationFactory import RandomRotationFactory
# from org.allbinary.log.LOGGING import LOGGING
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.GuiLog import GuiLog
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.w3c.dom.Node import Node
# from java.awt.GridLayout import GridLayout
# from java.awt.event.KeyEvent import KeyEvent
# from java.awt.event.MouseEvent import MouseEvent


def _CanvasJPanel_gridColor():
    from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
    return Color(int(BasicColorFactory.getInstance().WHITE))

lazy_static(CanvasJPanel, "gridColor", _CanvasJPanel_gridColor)

def _CanvasJPanel_backgroundColor():
    from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
    return Color(int(BasicColorFactory.getInstance().CLEAR_COLOR))

lazy_static(CanvasJPanel, "backgroundColor", _CanvasJPanel_backgroundColor)

