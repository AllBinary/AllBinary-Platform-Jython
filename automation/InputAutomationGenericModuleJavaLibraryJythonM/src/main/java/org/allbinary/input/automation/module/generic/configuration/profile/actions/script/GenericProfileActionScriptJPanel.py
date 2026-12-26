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
# package org.allbinary.input.automation.module.generic.configuration.profile.actions.script

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.automation.actions.script.JTreeInterface import JTreeInterface
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class GenericProfileActionScriptJPanel(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JPanel, JTreeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("defaultMutableTreeNode", None)
        vars(self).setdefault("genericProfileActionScript", None)
        vars(self).setdefault("actionScriptJTree", None)
        vars(self).setdefault("jScrollPane1", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.defaultMutableTreeNode = DefaultMutableTreeNode("Root")
        if "genericProfileActionScript" not in vars(self): self.genericProfileActionScript = None
        if "actionScriptJTree" not in vars(self): self.actionScriptJTree = None
        if "jScrollPane1" not in vars(self): self.jScrollPane1 = None
    

    def __init__(self):
        GenericProfileActionScriptJPanel._java_defaults(self)
        super(GenericProfileActionScriptJPanel, self).__init__()
        GenericProfileActionScriptJPanel._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.initComponents()
    

    def updateJTree(self):
        defaultTreeModel = DefaultTreeModel(self.getGenericProfileActionScript())
        self.getActionScriptJTree().setModel(defaultTreeModel)
        self.repaint()
        self.logUtil.putF("Updated UI", self, "updateJTree")
    

    def getGenericProfileActionScript(self):
        return self.genericProfileActionScript
    

    @java_hints(genericProfileActionScript="GenericProfileActionScript")
    def setGenericProfileActionScript(self, genericProfileActionScript):
        self.genericProfileActionScript = genericProfileActionScript
    

    def getActionScriptJTree(self):
        return self.actionScriptJTree
    

    @java_hints(actionScriptJTree="JTree")
    def setActionScriptJTree(self, actionScriptJTree):
        self.actionScriptJTree = actionScriptJTree
    

    def initComponents(self):
        self.jScrollPane1 = JScrollPane()
        self.actionScriptJTree = JTree()
        self.setLayout(GridLayout(1, 0))
        self.actionScriptJTree.setPreferredSize(Dimension(500, 500))
        _java_listener_owner = self
        class _JavaListenerN66909(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mouseClicked(self, evt):
                (self if hasattr(self, "actionScriptJTreeMouseClicked") else _java_listener_owner).actionScriptJTreeMouseClicked(evt)
            

            @java_hints(evt="MouseEvent")
            def mouseReleased(self, evt):
                (self if hasattr(self, "actionScriptJTreeMouseReleased") else _java_listener_owner).actionScriptJTreeMouseReleased(evt)
        self.actionScriptJTree.addMouseListener(_JavaListenerN66909()
            )
        self.jScrollPane1.setViewportView(self.actionScriptJTree)
        self.add(self.jScrollPane1)
    

    @java_hints(evt="MouseEvent")
    def actionScriptJTreeMouseReleased(self, evt):
        from ab.org.allbinary.input.automation.actions.script.condition.CustomTreeNodeInterface import CustomTreeNodeInterface
        button = evt.getButton()
        if button == MouseEvent.BUTTON3:
            treePath = self.getActionScriptJTree().getSelectionPath()
            if treePath is not None:
                anyType = treePath.getLastPathComponent()
                if isinstance(anyType, CustomTreeNodeInterface):
                    customTreeNodeInterface = anyType
                    jPopupMenu = customTreeNodeInterface.getJPopupMenu()
                    jPopupMenu.show(evt.getSource(), evt.getX(), evt.getY())
    

    @java_hints(evt="MouseEvent")
    def actionScriptJTreeMouseClicked(self, evt):
        pass
# from java.awt.event.MouseEvent import MouseEvent
# from javax.swing.JPopupMenu import JPopupMenu
# from javax.swing.JComponent import JComponent
# from javax.swing.tree.DefaultMutableTreeNode import DefaultMutableTreeNode
# from javax.swing.tree.DefaultTreeModel import DefaultTreeModel
# from javax.swing.tree.TreePath import TreePath
# from org.allbinary.input.automation.actions.script.condition.CustomTreeNodeInterface import CustomTreeNodeInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from java.awt.Dimension import Dimension
# from java.awt.GridLayout import GridLayout
# from java.awt.event.MouseAdapter import MouseAdapter
# from javax.swing.JScrollPane import JScrollPane
# from javax.swing.JTree import JTree


