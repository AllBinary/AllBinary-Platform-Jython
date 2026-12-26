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
# package org.allbinary.graphics.j2me.workarea

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.java.util.EventListener import EventListener
from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventListener import MyCanvasEventListener
# from javax.swing.JPanel import JPanel
from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanelInterface import WorkAreaJPanelInterface


@java_inherited_overloads
class WorkAreaJPanel(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JPanel, WorkAreaJPanelInterface, MyCanvasEventListener, EventListener, object))
    document = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("canvasJPanelList", None)
        vars(self).setdefault("canvasHolderJPanel", None)
        vars(self).setdefault("name", None)
        vars(self).setdefault("selectedFrame", 0)
        vars(self).setdefault("propertiesJPanel", None)
        vars(self).setdefault("workAreaJTreeJPanel", None)
        vars(self).setdefault("isPlaying_field", False)
        vars(self).setdefault("innerJPanel", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "canvasJPanelList" not in vars(self): self.canvasJPanelList = None
        if "canvasHolderJPanel" not in vars(self): self.canvasHolderJPanel = None
        if "name" not in vars(self): self.name = None
        if "selectedFrame" not in vars(self): self.selectedFrame = 0
        if "propertiesJPanel" not in vars(self): self.propertiesJPanel = None
        if "workAreaJTreeJPanel" not in vars(self): self.workAreaJTreeJPanel = None
        self.isPlaying_field = False
        if "innerJPanel" not in vars(self): self.innerJPanel = None

    def __init__(self, *args):
        if len(args) == 4:
            WorkAreaJPanel._constructor4(self, *args)
        elif len(args) == 2:
            WorkAreaJPanel._constructor2(self, *args)
    

    @java_hints(name="str", dimension="Dimension", x="int", y="int")
    def _constructor4(self, name, dimension, x, y):
        WorkAreaJPanel._java_defaults(self)
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJTreeJPanel import WorkAreaJTreeJPanel
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        super(WorkAreaJPanel, self).__init__()
        WorkAreaJPanel._init_fields(self)
        try:
            self.initComponents()
            self.name = name
            self.initMyComponents(dimension)
            self.workAreaJTreeJPanel = WorkAreaJTreeJPanel(self.name)
            canvasJPanel = CanvasJPanel(self.workAreaJTreeJPanel, self.getSize(), x, y)
            self.canvasJPanelList.add(canvasJPanel)
            self.selectedFrame = 0
            self.propertiesJPanel.set(self.workAreaJTreeJPanel)
            self.canvasHolderJPanel.add(canvasJPanel)
        except Exception as e:
            raise e
    

    @java_hints(workAreaDom="WorkAreaDom", dimension="Dimension")
    def _constructor2(self, workAreaDom, dimension):
        WorkAreaJPanel._java_defaults(self)
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        from ab.org.allbinary.log.LOGGING import LOGGING
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.w3c.dom.Node import Node
        super(WorkAreaJPanel, self).__init__()
        WorkAreaJPanel._init_fields(self)
        try:
            self.initComponents()
            self.name = workAreaDom.getName()
            self.initMyComponents(dimension)
            canvasNodeList = workAreaDom.getCanvasNodes()
            numberOfFrames = canvasNodeList.size()
            for index in range(0, numberOfFrames):
                node = canvasNodeList.get(index)
                canvasJPanel = CanvasJPanel(self.workAreaJTreeJPanel, self.getSize(), CanvasDom(node))
                self.canvasJPanelList.add(canvasJPanel)
            self.selectedFrame = 0
            self.canvasHolderJPanel.add(self.getCurrentFrame())
            self.propertiesJPanel.set(self.workAreaJTreeJPanel)
        except Exception as e:
            if LOGGING.contains(LOGGING.LOADINGERROR):
                self.logUtil.put("Constructor Error", self, "WorkAreaJPanel", e)
            raise e
    

    @java_hints(dimension="Dimension")
    def initMyComponents(self, dimension):
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJTreeJPanel import WorkAreaJTreeJPanel
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventService import MyCanvasEventService
        from ab.org.allbinary.graphics.j2me.workarea.properties.PropertiesJPanel import PropertiesJPanel
        from ab.org.allbinary.graphics.j2me.workarea.tools.ToolJPanel import ToolJPanel
        self.workAreaJTreeJPanel = WorkAreaJTreeJPanel(self.name)
        self.canvasHolderJPanel = JPanel()
        self.canvasHolderJPanel.setSize(dimension)
        self.canvasHolderJPanel.setLayout(GridLayout(1, 1))
        self.setSize(dimension)
        self.canvasJPanelList = LinkedList()
        gridBagLayout = GridBagLayout()
        gridBagConstraints = GridBagConstraints()
        self.innerJPanel.setLayout(gridBagLayout)
        gridBagConstraints.gridx = 0
        gridBagConstraints.gridy = 0
        gridBagConstraints.gridwidth = 1
        gridBagConstraints.fill = GridBagConstraints.BOTH
        gridBagConstraints.weightx = .05
        gridBagConstraints.weighty = .05
        toolJPanel = ToolJPanel()
        gridBagLayout.setConstraints(toolJPanel, gridBagConstraints)
        self.innerJPanel.add(toolJPanel)
        gridBagConstraints = GridBagConstraints()
        gridBagConstraints.gridx = 1
        gridBagConstraints.gridy = 0
        gridBagConstraints.gridwidth = 6
        gridBagConstraints.fill = GridBagConstraints.BOTH
        gridBagConstraints.weightx = 1
        gridBagConstraints.weighty = 1
        gridBagLayout.setConstraints(self.canvasHolderJPanel, gridBagConstraints)
        self.innerJPanel.add(self.canvasHolderJPanel)
        gridBagConstraints = GridBagConstraints()
        gridBagConstraints.gridx = 8
        gridBagConstraints.gridy = 0
        gridBagConstraints.gridwidth = GridBagConstraints.REMAINDER
        gridBagConstraints.fill = GridBagConstraints.BOTH
        gridBagConstraints.weightx = .1
        gridBagConstraints.weighty = .1
        self.propertiesJPanel = PropertiesJPanel()
        gridBagLayout.setConstraints(self.propertiesJPanel, gridBagConstraints)
        self.innerJPanel.add(self.propertiesJPanel)
        MyCanvasEventService.addListener(self)
    

    def getCanvasHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        from ab.org.allbinary.logic.StdUtil import StdUtil
        canvasJPanelHashMap = StdUtil.getInstance().createHashMap()
        size = self.canvasJPanelList.size()
        for index in range(0, size):
            canvasJPanel = self.canvasJPanelList.get(index)
            canvasJPanelHashMap.put(canvasJPanel.getTreeNode(), int(index))
        return canvasJPanelHashMap
    

    def play(self):
        with self._lock:
            return WorkAreaJPanel.__dict__["_play_unlocked"].__get__(self, WorkAreaJPanel)()

    def _play_unlocked(self):
        self.isPlaying_field = True
    

    def stop(self):
        with self._lock:
            return WorkAreaJPanel.__dict__["_stop_unlocked"].__get__(self, WorkAreaJPanel)()

    def _stop_unlocked(self):
        self.isPlaying_field = False
    

    def isPlaying(self):
        with self._lock:
            return WorkAreaJPanel.__dict__["_isPlaying_unlocked"].__get__(self, WorkAreaJPanel)()

    def _isPlaying_unlocked(self):
        return self.isPlaying_field
    

    def getName(self):
        return self.name
    

    @java_hints(value="str")
    def setName(self, value):
        self.name = value
    

    def disableCanvas(self):
        self.canvasHolderJPanel.removeAll()
    

    def enableCanvas(self):
        self.canvasHolderJPanel.add(self.getCurrentFrame())
    

    def deselect(self):
        java_super_call(super(WorkAreaJPanel, self), "setVisible", False)
    

    def select_j0(self):
        java_super_call(super(WorkAreaJPanel, self), "setVisible", True)
        if self.canvasHolderJPanel.getComponentCount() == 1:
            component = self.canvasHolderJPanel.getComponent(0)
            if component is not None:
                component.repaint()
    

    @java_hints(factor="int")
    def changeZoom(self, factor):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        size = self.canvasJPanelList.size()
        for index in range(0, size):
            canvasJPanel = self.canvasJPanelList.get(index)
            canvasJPanel.getGrid().setZoom(canvasJPanel.getGrid().getZoom() + factor)
    

    def getCurrentFrame(self):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        return self.canvasJPanelList.get(self.selectedFrame)
    

    @java_hints(newCanvasJPanel="CanvasJPanel")
    def initDuplicate(self, newCanvasJPanel):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        if newCanvasJPanel is not None:
            self.canvasJPanelList.add(newCanvasJPanel)
            (getattr(self, "select_j1_1", self.select) if type(self).__name__ == "WorkAreaJPanel" else self.select)((_jw if [_jw for _jw in (self.canvasJPanelList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(treeNode="MutableTreeNode")
    def duplicate_j1_1(self, treeNode):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        canvasJPanelHashMap = self.getCanvasHashMap()
        if canvasJPanelHashMap.containsKey(treeNode):
            frameInteger = canvasJPanelHashMap.get(treeNode)
            canvasJPanel = self.canvasJPanelList.get(int(frameInteger))
            self.initDuplicate(canvasJPanel.duplicate())
    

    # throws Exception
    @java_hints(increments="int", totalAngle="int")
    def autoRotate(self, increments, totalAngle):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        incrementAngle = (java_idiv(totalAngle, increments))
        for index in range(1, increments):
            canvasJPanel = self.getCurrentFrame()
            newCanvasJPanel = canvasJPanel.duplicate()
            newCanvasJPanel.setAngle(float((_jw if [_jw for _jw in (incrementAngle * index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
            self.initDuplicate(newCanvasJPanel)
    

    def explodeAll(self):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        canvasJPanel = self.getCurrentFrame()
        canvasJPanel.explodeAll()
    

    # throws Exception
    @java_hints(numberOfFrames="int", explodeType="int")
    def autoExplode_j2(self, numberOfFrames, explodeType):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        for index in range(1, numberOfFrames):
            canvasJPanel = self.getCurrentFrame()
            newCanvasJPanel = canvasJPanel.duplicate()
            newCanvasJPanel.explode((_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), explodeType)
            self.initDuplicate(newCanvasJPanel)
    

    # throws Exception
    def autoMirror(self):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        canvasJPanel = self.getCurrentFrame()
        newCanvasJPanel = canvasJPanel.duplicate()
        newCanvasJPanel.mirror()
        self.initDuplicate(newCanvasJPanel)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(index="int")
    def select_j1_1(self, index):
        with self._lock:
            return WorkAreaJPanel.__dict__["_select_j1_1_unlocked"].__get__(self, WorkAreaJPanel)(index)

    @java_hints(index="int")
    def _select_j1_1_unlocked(self, index):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        if index < self.canvasJPanelList.size():
            canvasJPanel = self.canvasJPanelList.get(index)
            if canvasJPanel is not None:
                self.canvasHolderJPanel.removeAll()
                self.canvasHolderJPanel.add(canvasJPanel)
                self.selectedFrame = index
                canvasJPanel.changed()
                self.canvasHolderJPanel.repaint()
                canvasJPanel.repaint()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(treeNode="MutableTreeNode")
    def select_j1_2(self, treeNode):
        from ab.java.util.HashMap import HashMap
        canvasJPanelHashMap = self.getCanvasHashMap()
        frameInteger = canvasJPanelHashMap.get(treeNode)
        if frameInteger is not None:
            (getattr(self, "select_j1_1", self.select) if type(self).__name__ == "WorkAreaJPanel" else self.select)(int(frameInteger))
    

    @staticmethod
    def getDocument():
        from ab.org.w3c.dom.Document import Document
        return WorkAreaJPanel.document
    

    # throws Exception
    def toDocument(self):
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaDom import WorkAreaDom
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaDom import WorkAreaDom
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaDom import WorkAreaDom
        from ab.org.allbinary.dom.DomHelper import DomHelper
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        WorkAreaJPanel.document = DomHelper.getInstance().createDocument()
        workAreaNode = WorkAreaJPanel.document.createElement(WorkAreaDom.WORKAREA)
        nameNode = WorkAreaJPanel.document.createElement(WorkAreaDom.NAME)
        nameTextNode = WorkAreaJPanel.document.createTextNode(self.name)
        nameNode.appendChild(nameTextNode)
        framesNode = WorkAreaJPanel.document.createElement(WorkAreaDom.FRAMES)
        size = self.canvasJPanelList.size()
        for index in range(0, size):
            canvasJPanel = self.canvasJPanelList.get(index)
            framesNode.appendChild(canvasJPanel.toDom())
        workAreaNode.appendChild(nameNode)
        workAreaNode.appendChild(framesNode)
        WorkAreaJPanel.document.appendChild(workAreaNode)
        return WorkAreaJPanel.document
    

    def initComponents(self):
        self.innerJPanel = JPanel()
        self.setLayout(GridLayout(1, 1))
        _java_listener_owner = self
        class _JavaListenerN73513(KeyAdapter):
            
            

            @java_hints(evt="KeyEvent")
            def keyTyped(self, evt):
                (self if hasattr(self, "innerJPanelKeyTyped") else _java_listener_owner).innerJPanelKeyTyped(evt)
            

            @java_hints(evt="KeyEvent")
            def keyPressed(self, evt):
                (self if hasattr(self, "innerJPanelKeyPressed") else _java_listener_owner).innerJPanelKeyPressed(evt)
            

            @java_hints(evt="KeyEvent")
            def keyReleased(self, evt):
                (self if hasattr(self, "innerJPanelKeyReleased") else _java_listener_owner).innerJPanelKeyReleased(evt)
        self.innerJPanel.addKeyListener(_JavaListenerN73513()
            )
        self.add(self.innerJPanel)
    

    @java_hints(evt="KeyEvent")
    def innerJPanelKeyReleased(self, evt):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        StatusFactory.getInstance().setStatus("Key Pressed1")
    

    @java_hints(evt="KeyEvent")
    def innerJPanelKeyPressed(self, evt):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        StatusFactory.getInstance().setStatus("Key Pressed2")
    

    @java_hints(evt="KeyEvent")
    def innerJPanelKeyTyped(self, evt):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        StatusFactory.getInstance().setStatus("Key Pressed3")
    

    @java_hints(keyEvent="KeyEvent")
    def keyPressed(self, keyEvent):
        self.getCurrentFrame().keyPressed(keyEvent)
    

    @java_hints(keyEvent="KeyEvent")
    def keyReleased(self, keyEvent):
        pass
    

    @java_hints(keyEvent="KeyEvent")
    def keyTyped(self, keyEvent):
        pass
    

    @java_hints(evt="MyCanvasEvent")
    def delete(self, evt):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        canvasJPanelHashMap = self.getCanvasHashMap()
        if canvasJPanelHashMap.containsKey(evt.getTreeNode()):
            self.canvasHolderJPanel.removeAll()
            frameInt = canvasJPanelHashMap.get(evt.getTreeNode())
            self.canvasJPanelList.remove(int(frameInt))
            (getattr(self, "select_j1_1", self.select) if type(self).__name__ == "WorkAreaJPanel" else self.select)(int(frameInt))
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(evt="MyCanvasEvent")
    def duplicate_j1_2(self, evt):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        (getattr(self, "duplicate_j1_1", self.duplicate) if type(self).__name__ == "WorkAreaJPanel" else self.duplicate)(evt.getTreeNode())

    def duplicate(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "MutableTreeNode" for base in type(args[0]).__mro__)):
            return WorkAreaJPanel.__dict__["duplicate_j1_1"].__get__(self, WorkAreaJPanel)(*args)
        if len(args) == 1:
            return WorkAreaJPanel.__dict__["duplicate_j1_2"].__get__(self, WorkAreaJPanel)(*args)
        implementation = WorkAreaJPanel.__dict__.get("duplicate_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, WorkAreaJPanel)(*args)
        return super(WorkAreaJPanel, self).duplicate(*args)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(evt="MyCanvasEvent")
    def select_j1_3(self, evt):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        (getattr(self, "select_j1_2", self.select) if type(self).__name__ == "WorkAreaJPanel" else self.select)(evt.getTreeNode())
        StatusFactory.getInstance().setStatus("Frame Selected")

    def select(self, *args):
        if len(args) == 1 and True and isinstance(args[0], (int, long)) and not isinstance(args[0], bool):
            return WorkAreaJPanel.__dict__["select_j1_1"].__get__(self, WorkAreaJPanel)(*args)
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "MutableTreeNode" for base in type(args[0]).__mro__)):
            return WorkAreaJPanel.__dict__["select_j1_2"].__get__(self, WorkAreaJPanel)(*args)
        if len(args) == 1:
            return WorkAreaJPanel.__dict__["select_j1_3"].__get__(self, WorkAreaJPanel)(*args)
        implementation = WorkAreaJPanel.__dict__.get("select_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, WorkAreaJPanel)(*args)
        return super(WorkAreaJPanel, self).select(*args)
    

    @java_hints(evt="MyCanvasEvent")
    def rotate(self, evt):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        canvasJPanelHashMap = self.getCanvasHashMap()
        treeNode = evt.getTreeNode()
        frameInt = canvasJPanelHashMap.get(evt.getTreeNode())
        canvasJPanel = self.canvasJPanelList.get(int(frameInt))
        if canvasJPanel is not None:
            canvasJPanel.addAngle(evt.getAngle())
            (getattr(self, "select_j1_1", self.select) if type(self).__name__ == "WorkAreaJPanel" else self.select)(int(frameInt))
        StatusFactory.getInstance().setStatus("Canvas Rotated")
    

    @java_hints(evt="MyCanvasEvent")
    def explode(self, evt):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        self.explodeAll()
    

    # throws Exception
    @java_hints(evt="MyCanvasEvent")
    def autoExplode_j1(self, evt):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        self.autoExplode(10, 0)

    def autoExplode(self, *args):
        implementation = WorkAreaJPanel.__dict__.get("autoExplode_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, WorkAreaJPanel)(*args)
        return super(WorkAreaJPanel, self).autoExplode(*args)
    

    # throws Exception
    def center_j0(self):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
        canvasJPanel = self.getCurrentFrame()
        canvasJPanel.center()
    

    # throws Exception
    @java_hints(evt="MyCanvasEvent")
    def center_j1(self, evt):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        self.center()

    def center(self, *args):
        implementation = WorkAreaJPanel.__dict__.get("center_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, WorkAreaJPanel)(*args)
        return super(WorkAreaJPanel, self).center(*args)
    

    def run(self):
        try:
            while True:
                if java_predicate(self, "isPlaying"):
                    size = self.canvasJPanelList.size()
                    for index in range(0, size):
                        if not (java_predicate(self, "isPlaying")):
                            break
                        (getattr(self, "select_j1_1", self.select) if type(self).__name__ == "WorkAreaJPanel" else self.select)(index)
                        time.sleep((100) / 1000)
                else:
                    time.sleep((500) / 1000)
                time.sleep((250) / 1000)
        except Exception as e:
            pass
# from java.awt.Component import Component
# from java.awt.Dimension import Dimension
# from java.awt.GridBagLayout import GridBagLayout
# from java.util.HashMap import HashMap
# from java.util.LinkedList import LinkedList
# from javax.swing import *
# from javax.swing.tree.MutableTreeNode import MutableTreeNode
# from org.allbinary.dom.DomHelper import DomHelper
# from org.allbinary.graphics.j2me.StatusFactory import StatusFactory
# from org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
# from org.allbinary.graphics.j2me.workarea.canvas.CanvasJPanel import CanvasJPanel
# from org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
# from org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventService import MyCanvasEventService
# from org.allbinary.graphics.j2me.workarea.properties.PropertiesJPanel import PropertiesJPanel
# from org.allbinary.graphics.j2me.workarea.tools.ToolJPanel import ToolJPanel
# from org.allbinary.log.LOGGING import LOGGING
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from java.awt.GridBagConstraints import GridBagConstraints
# from java.awt.GridLayout import GridLayout
# from java.awt.event.KeyAdapter import KeyAdapter
# from java.awt.event.KeyEvent import KeyEvent


