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
# package org.allbinary.input.automation.actions.script.condition.processors.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.automation.actions.script.condition.processors.input.BasicProfileActionScriptInput import BasicProfileActionScriptInput
from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputInterface import MouseActionScriptInputInterface


@java_inherited_overloads
class MouseActionScriptInput(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicProfileActionScriptInput, MouseActionScriptInputInterface))
    NAME = "Mouse"
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("point", None)
        vars(self).setdefault("buttons", 0)
        vars(self).setdefault("mouseActionScriptInputJPanel", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "point" not in vars(self): self.point = None
        if "buttons" not in vars(self): self.buttons = 0
        if "mouseActionScriptInputJPanel" not in vars(self): self.mouseActionScriptInputJPanel = None

    def __init__(self, *args):
        if len(args) == 1:
            MouseActionScriptInput._constructor1(self, *args)
        elif len(args) == 0:
            MouseActionScriptInput._constructor0(self, *args)
    

    @java_hints(node="Node")
    def _constructor1(self, node):
        MouseActionScriptInput._java_defaults(self)
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData import MouseActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData import MouseActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData import MouseActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData import MouseActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData import MouseActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputJPanel import MouseActionScriptInputJPanel
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        super(MouseActionScriptInput, self).__init__(MouseActionScriptInput.NAME, node)
        MouseActionScriptInput._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.point = Point()
        actionNode = DomSearchHelper.getNode(MouseActionScriptInputData.NAME, node.getChildNodes())
        if actionNode is not None:
            nodeList = actionNode.getChildNodes()
            for index in range(0, nodeList.getLength()):
                childNode = nodeList.item(index)
                if java_compare_to(childNode.getNodeName(), MouseActionScriptInputData.BUTTONS) == 0:
                    buttons = DomNodeHelper.getTextNodeValue(childNode)
                    self.setButtonClicks(int(int(buttons)))
                elif java_compare_to(childNode.getNodeName(), MouseActionScriptInputData.MOVE) == 0:
                    mouseXNode = DomSearchHelper.getNode(MouseActionScriptInputData.MOVE_X, childNode.getChildNodes())
                    mouseXString = DomNodeHelper.getTextNodeValue(mouseXNode)
                    mouseXInteger = int(mouseXString)
                    mouseYNode = DomSearchHelper.getNode(MouseActionScriptInputData.MOVE_Y, childNode.getChildNodes())
                    mouseYString = DomNodeHelper.getTextNodeValue(mouseYNode)
                    mouseYInteger = int(mouseYString)
                    newPoint = Point(int(mouseXInteger), int(mouseYInteger))
                    self.setPoint(newPoint)
                else:
                    raise Exception("Action Script Input Unknown Node")
        else:
            raise Exception("Action Script Input Node Null")
        self.setAllowsChildren(False)
        self.mouseActionScriptInputJPanel = MouseActionScriptInputJPanel(self)
    

    def _constructor0(self):
        MouseActionScriptInput._java_defaults(self)
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputJPanel import MouseActionScriptInputJPanel
        super(MouseActionScriptInput, self).__init__(MouseActionScriptInput.NAME)
        MouseActionScriptInput._init_fields(self)
        self.point = Point()
        self.setAllowsChildren(False)
        self.mouseActionScriptInputJPanel = MouseActionScriptInputJPanel(self)
    

    @java_hints(point="Point")
    def setPoint(self, point):
        self.point = point
    

    def getPoint(self):
        return self.point
    

    def getButtonClicks(self):
        return self.buttons
    

    @java_hints(buttons="int")
    def setButtonClicks(self, buttons):
        self.buttons = buttons
    

    def showDialog(self):
        self.mouseActionScriptInputJPanel.getMouseActionJDialog().setVisible(True)
    

    def toHashMap(self):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData import MouseActionScriptInputData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(MouseActionScriptInputData.BUTTONS, java_str(self.getButtonClicks()))
        self.logUtil.putF("HashMap: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "toHashMap()")
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData import MouseActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData import MouseActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData import MouseActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData import MouseActionScriptInputData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = java_super_call(super(MouseActionScriptInput, self), "toXmlNode", document)
        mouseNode = getattr(ModDomHelper, "createNodeWithValueNodes_j3_1", ModDomHelper.createNodeWithValueNodes)(document, MouseActionScriptInputData.NAME, self.toHashMap())
        node.appendChild(mouseNode)
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(MouseActionScriptInputData.MOVE_X, java_str(self.getPoint().x))
        hashMap.put(MouseActionScriptInputData.MOVE_Y, java_str(self.getPoint().y))
        mouseNode.appendChild(getattr(ModDomHelper, "createNodeWithValueNodes_j3_1", ModDomHelper.createNodeWithValueNodes)(document, MouseActionScriptInputData.MOVE, hashMap))
        return node
    

    # throws Exception
    @java_hints(frame="int")
    def process(self, frame):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.MouseInputAutomationProcessor import MouseInputAutomationProcessor
        MouseInputAutomationProcessor.process(self)
    

    def log(self):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        buttonStringBuffer = StringMaker()
        buttonStringBuffer.append("1: ")
        booleanFactory = BooleanFactory.getInstance()
        if (self.getButtonClicks() & InputEvent.BUTTON1_MASK) != 0:
            buttonStringBuffer.append(booleanFactory.TRUE_STRING)
        else:
            buttonStringBuffer.append(booleanFactory.FALSE_STRING)
        buttonStringBuffer.append(" 2: ")
        if (self.getButtonClicks() & InputEvent.BUTTON2_MASK) != 0:
            buttonStringBuffer.append(booleanFactory.TRUE_STRING)
        else:
            buttonStringBuffer.append(booleanFactory.FALSE_STRING)
        buttonStringBuffer.append(" 3: ")
        if (self.getButtonClicks() & InputEvent.BUTTON3_MASK) != 0:
            buttonStringBuffer.append(booleanFactory.TRUE_STRING)
        else:
            buttonStringBuffer.append(booleanFactory.FALSE_STRING)
        self.logUtil.putF("Input Type: " + (_js if [_js for _js in (self.getInputRobotInterface().getName(),)][0] is not None else "null") + " Point: " + java_str(self.getPoint()) + " Buttons Clicked: " + (_js if [_js for _js in (unicode(buttonStringBuffer),)][0] is not None else "null"), self, "log")
# from java.awt.Point import Point
# from java.awt.event.InputEvent import InputEvent
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


