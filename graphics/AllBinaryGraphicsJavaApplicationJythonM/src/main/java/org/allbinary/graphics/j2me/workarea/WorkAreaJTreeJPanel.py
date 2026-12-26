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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class WorkAreaJTreeJPanel(JPanel):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("rootTreeNode", None)
        vars(self).setdefault("workAreaJTree", None)
        vars(self).setdefault("highlightedBasicArrayList", None)
        vars(self).setdefault("copyJMenuItem", None)
        vars(self).setdefault("deleteJMenuItem", None)
        vars(self).setdefault("itemJPopupMenu", None)
        vars(self).setdefault("itemJScrollPane1", None)
        vars(self).setdefault("rotateJMenuItem", None)
        vars(self).setdefault("workAreaPropertiesJPanel", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "rootTreeNode" not in vars(self): self.rootTreeNode = None
        if "workAreaJTree" not in vars(self): self.workAreaJTree = None
        if "highlightedBasicArrayList" not in vars(self): self.highlightedBasicArrayList = None
        if "copyJMenuItem" not in vars(self): self.copyJMenuItem = None
        if "deleteJMenuItem" not in vars(self): self.deleteJMenuItem = None
        if "itemJPopupMenu" not in vars(self): self.itemJPopupMenu = None
        if "itemJScrollPane1" not in vars(self): self.itemJScrollPane1 = None
        if "rotateJMenuItem" not in vars(self): self.rotateJMenuItem = None
        if "workAreaPropertiesJPanel" not in vars(self): self.workAreaPropertiesJPanel = None
    

    @java_hints(workAreaName="str")
    def __init__(self, workAreaName):
        WorkAreaJTreeJPanel._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(WorkAreaJTreeJPanel, self).__init__()
        WorkAreaJTreeJPanel._init_fields(self)
        self.initComponents()
        self.rootTreeNode = DefaultMutableTreeNode(workAreaName)
        self.workAreaPropertiesJPanel.removeAll()
        self.updateTree()
        self.highlightedBasicArrayList = BasicArrayListD()
    

    @java_hints(treeNode="MutableTreeNode")
    def add(self, treeNode):
        self.rootTreeNode.add(treeNode)
    

    def updateTree(self):
        self.workAreaJTree = JTree(self.rootTreeNode)
        _java_listener_owner = self
        class _JavaListenerN66826(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "workAreaJTreeMousePressed") else _java_listener_owner).workAreaJTreeMousePressed(evt)
        self.workAreaJTree.addMouseListener(_JavaListenerN66826()
            )
        self.workAreaPropertiesJPanel.removeAll()
        self.workAreaPropertiesJPanel.add(self.workAreaJTree)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(treePathArray="list[TreePath]")
    def getNode_j1_1(self, treePathArray):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        basicArrayList = BasicArrayListD()
        if treePathArray is not None:
            for index in range(0, len(treePathArray)):
                basicArrayList.add((getattr(self, "getNode_j1_2", self.getNode) if type(self).__name__ == "WorkAreaJTreeJPanel" else self.getNode)(treePathArray[index]))
        return basicArrayList
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(treePath="TreePath")
    def getNode_j1_2(self, treePath):
        if treePath is not None:
            obj = treePath.getPath()
            if obj is not None:
                node = obj[len(obj) - 1]
                return node
        return None

    def getNode(self, *args):
        if len(args) == 1 and True and (args[0] is None or isinstance(args[0], list)):
            return WorkAreaJTreeJPanel.__dict__["getNode_j1_1"].__get__(self, WorkAreaJTreeJPanel)(*args)
        if len(args) == 1:
            return WorkAreaJTreeJPanel.__dict__["getNode_j1_2"].__get__(self, WorkAreaJTreeJPanel)(*args)
        implementation = WorkAreaJTreeJPanel.__dict__.get("getNode_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, WorkAreaJTreeJPanel)(*args)
        return super(WorkAreaJTreeJPanel, self).getNode(*args)
    

    # throws Exception
    def deselectAll(self):
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventService import MyGraphicItemEventService
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventSource import MyGraphicItemEventSource
        size = self.highlightedBasicArrayList.size()
        self.logUtil.putF("size: " + unicode(size), self, "deselectAll")
        for index in range(0, size):
            node = self.highlightedBasicArrayList.get(index)
            MyGraphicItemEventService.fire(MyGraphicItemEvent(MyGraphicItemEventSource(MyGraphicItemEventService.DESELECT, node)))
        self.highlightedBasicArrayList.clear()
    

    # throws Exception
    @java_hints(node="DefaultMutableTreeNode")
    def selectGraphicItem(self, node):
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventService import MyGraphicItemEventService
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventSource import MyGraphicItemEventSource
        self.highlightedBasicArrayList.add(node)
        MyGraphicItemEventService.fire(MyGraphicItemEvent(MyGraphicItemEventSource(MyGraphicItemEventService.SELECT, node)))
    

    # throws Exception
    @java_hints(node="DefaultMutableTreeNode")
    def removeGraphicItem(self, node):
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventService import MyGraphicItemEventService
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventSource import MyGraphicItemEventSource
        MyGraphicItemEventService.fire(MyGraphicItemEvent(MyGraphicItemEventSource(MyGraphicItemEventService.DELETE, node)))
    

    # throws Exception
    @java_hints(node="DefaultMutableTreeNode")
    def removeCanvas(self, node):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventService import MyCanvasEventService
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventSource import MyCanvasEventSource
        MyCanvasEventService.fire(MyCanvasEvent(MyCanvasEventSource(MyCanvasEventService.DELETE, node)))
    

    # throws Exception
    @java_hints(treePath="TreePath")
    def remove(self, treePath):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasTreeLabel import CanvasTreeLabel
        node = (getattr(self, "getNode_j1_2", self.getNode) if type(self).__name__ == "WorkAreaJTreeJPanel" else self.getNode)(treePath)
        if node is not None:
            if isinstance(node.getUserObject(), CanvasTreeLabel):
                self.removeCanvas(node)
            else:
                self.removeGraphicItem(node)
        parent = node.getParent()
        parent.remove(node)
    

    # throws Exception
    def copy_j0(self):
        treePath = self.workAreaJTree.getSelectionPath()
        self.copy(treePath)
        self.updateTree()
        self.expand()
        self.repaint()
    

    # throws Exception
    @java_hints(treePath="TreePath")
    def copy_j1(self, treePath):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasTreeLabel import CanvasTreeLabel
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventService import MyCanvasEventService
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventSource import MyCanvasEventSource
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventService import MyGraphicItemEventService
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventSource import MyGraphicItemEventSource
        node = (getattr(self, "getNode_j1_2", self.getNode) if type(self).__name__ == "WorkAreaJTreeJPanel" else self.getNode)(treePath)
        if node is not None:
            if isinstance(node.getUserObject(), CanvasTreeLabel):
                MyCanvasEventService.fire(MyCanvasEvent(MyCanvasEventSource(MyCanvasEventService.DUPLICATE, node)))
            else:
                MyGraphicItemEventService.fire(MyGraphicItemEvent(MyGraphicItemEventSource(MyGraphicItemEventService.DUPLICATE, node)))

    def copy(self, *args):
        implementation = WorkAreaJTreeJPanel.__dict__.get("copy_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, WorkAreaJTreeJPanel)(*args)
        return super(WorkAreaJTreeJPanel, self).copy(*args)
    

    # throws Exception
    @java_hints(treePath="TreePath", angle="float")
    def rotate(self, treePath, angle):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasTreeLabel import CanvasTreeLabel
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventService import MyCanvasEventService
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventSource import MyCanvasEventSource
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventService import MyGraphicItemEventService
        from ab.org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventSource import MyGraphicItemEventSource
        node = (getattr(self, "getNode_j1_2", self.getNode) if type(self).__name__ == "WorkAreaJTreeJPanel" else self.getNode)(treePath)
        if node is not None:
            if isinstance(node.getUserObject(), CanvasTreeLabel):
                MyCanvasEventService.fire(MyCanvasEvent(MyCanvasEventSource(MyCanvasEventService.ROTATE, angle, node)))
            else:
                MyGraphicItemEventService.fire(MyGraphicItemEvent(MyGraphicItemEventSource(MyGraphicItemEventService.ROTATE, angle, node)))
    

    def getRootTreeNode(self):
        return self.rootTreeNode
    

    def expand_j0(self):
        self.workAreaJTree.expandRow(0)
        self.workAreaJTree.expandRow(1)
    

    @java_hints(treePath="TreePath")
    def expand_j1(self, treePath):
        self.workAreaJTree.expandPath(treePath)

    def expand(self, *args):
        implementation = WorkAreaJTreeJPanel.__dict__.get("expand_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, WorkAreaJTreeJPanel)(*args)
        return super(WorkAreaJTreeJPanel, self).expand(*args)
    

    def initComponents(self):
        self.itemJPopupMenu = JPopupMenu()
        self.deleteJMenuItem = JMenuItem()
        self.copyJMenuItem = JMenuItem()
        self.rotateJMenuItem = JMenuItem()
        self.itemJScrollPane1 = JScrollPane()
        self.workAreaPropertiesJPanel = JPanel()
        _java_listener_owner = self
        class _JavaListenerN69996(PopupMenuListener):
            
            

            @java_hints(evt="PopupMenuEvent")
            def popupMenuCanceled(self, evt):
                pass
            

            @java_hints(evt="PopupMenuEvent")
            def popupMenuWillBecomeInvisible(self, evt):
                (self if hasattr(self, "itemJPopupMenuPopupMenuWillBecomeInvisible") else _java_listener_owner).itemJPopupMenuPopupMenuWillBecomeInvisible(evt)
            

            @java_hints(evt="PopupMenuEvent")
            def popupMenuWillBecomeVisible(self, evt):
                (self if hasattr(self, "itemJPopupMenuPopupMenuWillBecomeVisible") else _java_listener_owner).itemJPopupMenuPopupMenuWillBecomeVisible(evt)
        self.itemJPopupMenu.addPopupMenuListener(_JavaListenerN69996()
            )
        self.deleteJMenuItem.setText("Delete")
        _java_listener_owner = self
        class _JavaListenerN70244(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "deleteJMenuItemMousePressed") else _java_listener_owner).deleteJMenuItemMousePressed(evt)
        self.deleteJMenuItem.addMouseListener(_JavaListenerN70244()
            )
        self.itemJPopupMenu.add(self.deleteJMenuItem)
        self.copyJMenuItem.setText("Copy")
        _java_listener_owner = self
        class _JavaListenerN70420(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "copyJMenuItemMousePressed") else _java_listener_owner).copyJMenuItemMousePressed(evt)
        self.copyJMenuItem.addMouseListener(_JavaListenerN70420()
            )
        self.itemJPopupMenu.add(self.copyJMenuItem)
        self.rotateJMenuItem.setText("Rotate 45*")
        _java_listener_owner = self
        class _JavaListenerN70596(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "rotateJMenuItemMousePressed") else _java_listener_owner).rotateJMenuItemMousePressed(evt)
        self.rotateJMenuItem.addMouseListener(_JavaListenerN70596()
            )
        self.itemJPopupMenu.add(self.rotateJMenuItem)
        self.setLayout(GridLayout(1, 1))
        _java_listener_owner = self
        class _JavaListenerN70780(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "workAreaPropertiesJPanelMousePressed") else _java_listener_owner).workAreaPropertiesJPanelMousePressed(evt)
        self.workAreaPropertiesJPanel.addMouseListener(_JavaListenerN70780()
            )
        self.workAreaPropertiesJPanel.setLayout(GridLayout(1, 0))
        self.itemJScrollPane1.setViewportView(self.workAreaPropertiesJPanel)
        self.add(self.itemJScrollPane1)
    

    @java_hints(evt="MouseEvent")
    def rotateJMenuItemMousePressed(self, evt):
        try:
            treePath = self.workAreaJTree.getSelectionPath()
            self.rotate(treePath, 45.0)
            self.updateTree()
            self.expand()
            self.repaint()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "rotateJMenuItemMousePressed", e)
    

    @java_hints(evt="MouseEvent")
    def workAreaJTreeMousePressed(self, evt):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasTreeLabel import CanvasTreeLabel
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventService import MyCanvasEventService
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventSource import MyCanvasEventSource
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            selectedTreePathArray = self.workAreaJTree.getSelectionPaths()
            list_ = (getattr(self, "getNode_j1_1", self.getNode) if type(self).__name__ == "WorkAreaJTreeJPanel" else self.getNode)(selectedTreePathArray)
            if list_.size() > 0:
                if (evt.getModifiers() & evt.BUTTON3_MASK) == evt.BUTTON3_MASK:
                    for index in range(0, len(selectedTreePathArray)):
                        defaultMutableTreeNode = list_.get(index)
                        if isinstance(defaultMutableTreeNode.getUserObject(), CanvasTreeLabel):
                            self.itemJPopupMenu.show(self, evt.getX(), evt.getY())
                        else:
                            self.itemJPopupMenu.show(self, evt.getX(), evt.getY())
                if (evt.getModifiers() & evt.BUTTON1_MASK) == evt.BUTTON1_MASK:
                    self.deselectAll()
                    for index in range(0, len(selectedTreePathArray)):
                        defaultMutableTreeNode = list_.get(index)
                        if isinstance(defaultMutableTreeNode.getUserObject(), CanvasTreeLabel):
                            MyCanvasEventService.fire(MyCanvasEvent(MyCanvasEventSource(MyCanvasEventService.SELECT, defaultMutableTreeNode)))
                        else:
                            self.selectGraphicItem(defaultMutableTreeNode)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "workAreaJTreeMousePressed", e)
    

    @java_hints(evt="PopupMenuEvent")
    def itemJPopupMenuPopupMenuWillBecomeInvisible(self, evt):
        pass
    

    @java_hints(evt="PopupMenuEvent")
    def itemJPopupMenuPopupMenuWillBecomeVisible(self, evt):
        pass
    

    @java_hints(evt="MouseEvent")
    def copyJMenuItemMousePressed(self, evt):
        try:
            self.copy()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "copyJMenuItemMousePressed", e)
    

    @java_hints(evt="MouseEvent")
    def deleteJMenuItemMousePressed(self, evt):
        try:
            selectedTreePathArray = self.workAreaJTree.getSelectionPaths()
            for index in range(0, len(selectedTreePathArray)):
                treePath = selectedTreePathArray[index]
                self.remove(treePath)
                self.updateTree()
                self.expand()
                self.repaint()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "deleteJMenuItemMousePressed", e)
    

    @java_hints(evt="MouseEvent")
    def workAreaPropertiesJPanelMousePressed(self, evt):
        pass
# from javax.swing.JTree import JTree
# from javax.swing.tree.DefaultMutableTreeNode import DefaultMutableTreeNode
# from javax.swing.tree.MutableTreeNode import MutableTreeNode
# from javax.swing.tree.TreePath import TreePath
# from org.allbinary.graphics.j2me.workarea.canvas.CanvasTreeLabel import CanvasTreeLabel
# from org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
# from org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventService import MyCanvasEventService
# from org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventSource import MyCanvasEventSource
# from org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEvent import MyGraphicItemEvent
# from org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventService import MyGraphicItemEventService
# from org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventSource import MyGraphicItemEventSource
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from java.awt.GridLayout import GridLayout
# from java.awt.event.MouseAdapter import MouseAdapter
# from java.awt.event.MouseEvent import MouseEvent
# from javax.swing.JMenuItem import JMenuItem
# from javax.swing.JPopupMenu import JPopupMenu
# from javax.swing.JScrollPane import JScrollPane
# from javax.swing.event.PopupMenuEvent import PopupMenuEvent
# from javax.swing.event.PopupMenuListener import PopupMenuListener


