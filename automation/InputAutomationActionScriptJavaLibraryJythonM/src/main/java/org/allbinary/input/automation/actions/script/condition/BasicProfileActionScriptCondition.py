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
# package org.allbinary.input.automation.actions.script.condition

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.automation.actions.script.ProfileActionScriptItem import ProfileActionScriptItem
from ab.org.allbinary.input.automation.actions.script.condition.ProfileActionScriptConditionInterface import ProfileActionScriptConditionInterface


@java_inherited_overloads
class BasicProfileActionScriptCondition(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ProfileActionScriptItem, ProfileActionScriptConditionInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("profileActionProcessorInterfaceVector", None)
        vars(self).setdefault("profileActionConditionInterfaceVector", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "profileActionProcessorInterfaceVector" not in vars(self): self.profileActionProcessorInterfaceVector = None
        if "profileActionConditionInterfaceVector" not in vars(self): self.profileActionConditionInterfaceVector = None

    def __init__(self, *args):
        if len(args) == 2:
            BasicProfileActionScriptCondition._constructor2(self, *args)
        elif len(args) == 1:
            BasicProfileActionScriptCondition._constructor1(self, *args)
    

    @java_hints(label="str", node="Node")
    def _constructor2(self, label, node):
        BasicProfileActionScriptCondition._java_defaults(self)
        from ab.org.allbinary.input.automation.actions.script.condition.GenericProfileActionScriptConditionData import GenericProfileActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ProfileActionScriptConditionFactory import ProfileActionScriptConditionFactory
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.GenericProfileActionScriptInputData import GenericProfileActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.ProfileActionScriptInputFactory import ProfileActionScriptInputFactory
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.GenericProfileActionScriptOutputData import GenericProfileActionScriptOutputData
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ProfileActionScriptOutputFactory import ProfileActionScriptOutputFactory
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        super(BasicProfileActionScriptCondition, self).__init__(label, node)
        BasicProfileActionScriptCondition._init_fields(self)
        self.init()
        nodeList = node.getChildNodes()
        index = 0
        while index < nodeList.getLength():
            actionItemNode = nodeList.item(index)
            if actionItemNode.getNodeType() == Node.ELEMENT_NODE:
                if java_compare_to(actionItemNode.getNodeName(), GenericProfileActionScriptConditionData.NAME) == 0:
                    self.addCondition(ProfileActionScriptConditionFactory.getInstance(actionItemNode))
                elif java_compare_to(actionItemNode.getNodeName(), GenericProfileActionScriptInputData.NAME) == 0:
                    self.addProcessor(ProfileActionScriptInputFactory.getInstance(actionItemNode))
                elif java_compare_to(actionItemNode.getNodeName(), GenericProfileActionScriptOutputData.NAME) == 0:
                    self.addProcessor(ProfileActionScriptOutputFactory.getInstance(actionItemNode))
            index += 1
    

    # throws Exception
    @java_hints(node="Node")
    def addProcessorNodes(self, node):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.GenericProfileActionScriptInputData import GenericProfileActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.ProfileActionScriptInputFactory import ProfileActionScriptInputFactory
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.GenericProfileActionScriptOutputData import GenericProfileActionScriptOutputData
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ProfileActionScriptOutputFactory import ProfileActionScriptOutputFactory
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        nodeList = node.getChildNodes()
        index = 0
        while index < nodeList.getLength():
            processorActionItemNode = nodeList.item(index)
            if java_compare_to(processorActionItemNode.getNodeName(), GenericProfileActionScriptInputData.NAME) == 0:
                self.addProcessor(ProfileActionScriptInputFactory.getInstance(processorActionItemNode))
            elif java_compare_to(processorActionItemNode.getNodeName(), GenericProfileActionScriptOutputData.NAME) == 0:
                self.addProcessor(ProfileActionScriptOutputFactory.getInstance(processorActionItemNode))
            index += 1
    

    @java_hints(label="str")
    def _constructor1(self, label):
        BasicProfileActionScriptCondition._java_defaults(self)
        super(BasicProfileActionScriptCondition, self).__init__(label)
        BasicProfileActionScriptCondition._init_fields(self)
        self.init()
    

    def init(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.setProfileActionProcessorInterfaceVector(BasicArrayListD())
        self.setProfileActionConditionInterfaceVector(BasicArrayListD())
        self.getJPopupMenu().add(self.getConditionJPopupMenu())
        self.getJPopupMenu().add(self.getInputJPopupMenu())
        self.getJPopupMenu().add(self.getOutputJPopupMenu())
    

    def getConditionJPopupMenu(self):
        jMenu = JMenu(self.NEW_CONDITION)
        jMenuItemColorAt = JMenuItem(self.NEW_COLOR_AT)
        jMenuItemAlways = JMenuItem(self.NEW_ALWAYS)
        jMenuItemTimeInterval = JMenuItem(self.NEW_TIME_INTERVAL)
        jMenuItemColorAt.addActionListener(self)
        jMenuItemAlways.addActionListener(self)
        jMenuItemTimeInterval.addActionListener(self)
        jMenu.add(jMenuItemColorAt)
        jMenu.add(jMenuItemAlways)
        jMenu.add(jMenuItemTimeInterval)
        return jMenu
    

    def getInputJPopupMenu(self):
        jMenu = JMenu(self.NEW_INPUT)
        jMenuItemKey = JMenuItem(self.NEW_KEY_INPUT)
        jMenuItemMouse = JMenuItem(self.NEW_MOUSE_INPUT)
        jMenuItemJoystick = JMenuItem(self.NEW_JOYSTICK_INPUT)
        jMenuItemKey.addActionListener(self)
        jMenuItemMouse.addActionListener(self)
        jMenuItemJoystick.addActionListener(self)
        jMenu.add(jMenuItemKey)
        jMenu.add(jMenuItemMouse)
        jMenu.add(jMenuItemJoystick)
        return jMenu
    

    def getOutputJPopupMenu(self):
        jMenu = JMenu(self.NEW_OUTPUT)
        jMenuItemImage = JMenuItem(self.NEW_IMAGE_OUTPUT)
        jMenuItemImage.addActionListener(self)
        jMenu.add(jMenuItemImage)
        return jMenu
    

    @java_hints(profileActionProcessorInterface="ProfileActionScriptProcessorInterface")
    def addProcessor(self, profileActionProcessorInterface):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.ProfileActionScriptProcessorInterface import ProfileActionScriptProcessorInterface
        self.logUtil.putF(self.commonStrings.START, self, "addInput")
        self.getProfileActionProcessorInterfaceVector().add(profileActionProcessorInterface)
        self.add(profileActionProcessorInterface)
    

    @java_hints(profileActionProcessorInterface="ProfileActionScriptProcessorInterface")
    def removeProcessor(self, profileActionProcessorInterface):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.ProfileActionScriptProcessorInterface import ProfileActionScriptProcessorInterface
        self.logUtil.putF(self.commonStrings.START, self, "removeInput")
        self.getProfileActionProcessorInterfaceVector().remove(profileActionProcessorInterface)
        self.remove(profileActionProcessorInterface)
    

    @java_hints(profileActionScriptNodeInterface="ProfileActionScriptNodeInterface")
    def removeCondition(self, profileActionScriptNodeInterface):
        from ab.org.allbinary.input.automation.actions.script.ProfileActionScriptNodeInterface import ProfileActionScriptNodeInterface
        self.logUtil.putF(self.commonStrings.START, self, "removeCondition")
        self.getProfileActionConditionInterfaceVector().remove(profileActionScriptNodeInterface)
        self.remove(profileActionScriptNodeInterface)
    

    @java_hints(profileActionScriptNodeInterface="ProfileActionScriptNodeInterface")
    def addCondition(self, profileActionScriptNodeInterface):
        from ab.org.allbinary.input.automation.actions.script.ProfileActionScriptNodeInterface import ProfileActionScriptNodeInterface
        self.logUtil.putF(self.commonStrings.START, self, "addCondition")
        self.getProfileActionConditionInterfaceVector().add(profileActionScriptNodeInterface)
        self.add(profileActionScriptNodeInterface)
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.actions.script.condition.GenericProfileActionScriptConditionData import GenericProfileActionScriptConditionData
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.input.automation.actions.script.condition.processors.ProfileActionScriptProcessorInterface import ProfileActionScriptProcessorInterface
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(GenericProfileActionScriptConditionData.NAME)
        profileActionConditionInterfaceVector = self.getProfileActionConditionInterfaceVector()
        size = profileActionConditionInterfaceVector.size()
        for index in range(0, size):
            profileActionConditionInterface = profileActionConditionInterfaceVector.get(index)
            node.appendChild(profileActionConditionInterface.toXmlNode(document))
        profileActionProcessorInterfaceVector = self.getProfileActionProcessorInterfaceVector()
        size2 = profileActionProcessorInterfaceVector.size()
        for index in range(0, size2):
            profileActionProcessorInterface = profileActionProcessorInterfaceVector.get(index)
            node.appendChild(profileActionProcessorInterface.toXmlNode(document))
        return node
    

    def getProfileActionConditionInterfaceVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.profileActionConditionInterfaceVector
    

    @java_hints(profileActionConditionInterfaceVector="BasicArrayList")
    def setProfileActionConditionInterfaceVector(self, profileActionConditionInterfaceVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.profileActionConditionInterfaceVector = profileActionConditionInterfaceVector
    

    @java_hints(actionEvent="ActionEvent")
    def actionPerformed(self, actionEvent):
        from ab.org.allbinary.input.automation.actions.script.condition.TimeIntervalActionScriptCondition import TimeIntervalActionScriptCondition
        from ab.org.allbinary.input.automation.actions.script.condition.AlwaysActionScriptCondition import AlwaysActionScriptCondition
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptCondition import ColorAtActionScriptCondition
        from ab.org.allbinary.input.automation.actions.script.JTreeInterfaceFactory import JTreeInterfaceFactory
        from ab.org.allbinary.input.automation.actions.script.ProfileActionScriptNodeInterface import ProfileActionScriptNodeInterface
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInput import KeyboardActionScriptInput
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInput import MouseActionScriptInput
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutput import ImageActionScriptOutput
        try:
            java_super_call(super(BasicProfileActionScriptCondition, self), "actionPerformed", actionEvent)
            if java_compare_to(actionEvent.getActionCommand(), self.DELETE) == 0:
                if isinstance(self.getParent(), ProfileActionScriptNodeInterface):
                    profileActionScriptNodeInterface = self.getParent()
                    profileActionScriptNodeInterface.removeCondition(self)
                    JTreeInterfaceFactory.getInstance().getJTreeInterface().updateJTree()
            elif java_compare_to(actionEvent.getActionCommand(), self.NEW_COLOR_AT) == 0:
                self.addCondition(ColorAtActionScriptCondition())
                self.updateTree()
            elif java_compare_to(actionEvent.getActionCommand(), self.NEW_ALWAYS) == 0:
                self.addCondition(AlwaysActionScriptCondition())
                self.updateTree()
            elif java_compare_to(actionEvent.getActionCommand(), self.NEW_TIME_INTERVAL) == 0:
                self.addCondition(TimeIntervalActionScriptCondition())
                self.updateTree()
            elif java_compare_to(actionEvent.getActionCommand(), self.NEW_KEY_INPUT) == 0:
                self.addProcessor(KeyboardActionScriptInput())
                self.updateTree()
            elif java_compare_to(actionEvent.getActionCommand(), self.NEW_MOUSE_INPUT) == 0:
                self.addProcessor(MouseActionScriptInput())
                self.updateTree()
            elif java_compare_to(actionEvent.getActionCommand(), self.NEW_IMAGE_OUTPUT) == 0:
                self.addProcessor(ImageActionScriptOutput())
                self.updateTree()
        except Exception as e:
            self.logUtil.put("Error", self, "actionPerformed", e)
    

    def getProfileActionProcessorInterfaceVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.profileActionProcessorInterfaceVector
    

    @java_hints(profileActionProcessorInterfaceVector="BasicArrayList")
    def setProfileActionProcessorInterfaceVector(self, profileActionProcessorInterfaceVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.profileActionProcessorInterfaceVector = profileActionProcessorInterfaceVector
    

    def updateTree(self):
        from ab.org.allbinary.input.automation.actions.script.JTreeInterfaceFactory import JTreeInterfaceFactory
        JTreeInterfaceFactory.getInstance().getJTreeInterface().updateJTree()
        treePath = TreePath(self)
        JTreeInterfaceFactory.getInstance().getJTreeInterface().getActionScriptJTree().expandPath(treePath)
    

    # throws Exception
    @java_hints(frame="int")
    def shouldProcess(self, frame):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        profileActionConditionInterfaceVector = self.getProfileActionConditionInterfaceVector()
        size = profileActionConditionInterfaceVector.size()
        for index in range(0, size):
            profileActionScriptConditionInterface = profileActionConditionInterfaceVector.get(index)
            if not (profileActionScriptConditionInterface.shouldProcess(frame)):
                return False
        return True
    

    # throws Exception
    @java_hints(frame="int")
    def process(self, frame):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.input.automation.actions.script.condition.processors.ProfileActionScriptProcessorInterface import ProfileActionScriptProcessorInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append("Start - Processing ").appendint(self.getProfileActionProcessorInterfaceVector().size()).append(" inputs")), self, self.commonStrings.PROCESS)
        profileActionProcessorInterfaceVector = self.getProfileActionProcessorInterfaceVector()
        size = profileActionProcessorInterfaceVector.size()
        for index in range(0, size):
            profileActionScriptProcessorInterface = profileActionProcessorInterfaceVector.get(index)
            profileActionScriptProcessorInterface.process(frame)
# from java.awt.event.ActionEvent import ActionEvent
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.swing.JMenu import JMenu
# from javax.swing.JMenuItem import JMenuItem
# from javax.swing.tree.TreePath import TreePath
# from org.allbinary.input.automation.actions.script.JTreeInterfaceFactory import JTreeInterfaceFactory
# from org.allbinary.input.automation.actions.script.ProfileActionScriptNodeInterface import ProfileActionScriptNodeInterface
# from org.allbinary.input.automation.actions.script.condition.processors.ProfileActionScriptProcessorInterface import ProfileActionScriptProcessorInterface
# from org.allbinary.input.automation.actions.script.condition.processors.input.GenericProfileActionScriptInputData import GenericProfileActionScriptInputData
# from org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInput import KeyboardActionScriptInput
# from org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInput import MouseActionScriptInput
# from org.allbinary.input.automation.actions.script.condition.processors.input.ProfileActionScriptInputFactory import ProfileActionScriptInputFactory
# from org.allbinary.input.automation.module.actions.script.condition.processors.output.GenericProfileActionScriptOutputData import GenericProfileActionScriptOutputData
# from org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutput import ImageActionScriptOutput
# from org.allbinary.input.automation.module.actions.script.condition.processors.output.ProfileActionScriptOutputFactory import ProfileActionScriptOutputFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


