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
from ab.org.allbinary.input.automation.actions.script.condition.processors.BasicProfileActionScriptProcessor import BasicProfileActionScriptProcessor
from ab.org.allbinary.input.automation.actions.script.condition.processors.input.ProfileActionScriptInputInterface import ProfileActionScriptInputInterface


@java_inherited_overloads
class BasicProfileActionScriptInput(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicProfileActionScriptProcessor, ProfileActionScriptInputInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("inputRobotInterface", None)
        vars(self).setdefault("time", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "inputRobotInterface" not in vars(self): self.inputRobotInterface = None
        if "time" not in vars(self): self.time = 0

    def __init__(self, *args):
        if len(args) == 2:
            BasicProfileActionScriptInput._constructor2(self, *args)
        elif len(args) == 1:
            BasicProfileActionScriptInput._constructor1(self, *args)
    

    @java_hints(label="str", node="Node")
    def _constructor2(self, label, node):
        BasicProfileActionScriptInput._java_defaults(self)
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.GenericProfileActionScriptInputData import GenericProfileActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.GenericProfileActionScriptInputData import GenericProfileActionScriptInputData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
        from ab.org.w3c.dom.Node import Node
        super(BasicProfileActionScriptInput, self).__init__(label, node)
        BasicProfileActionScriptInput._init_fields(self)
        self.logUtil.putF((self.commonStrings.START if self.commonStrings.START is not None else "null") + (label if label is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
        actionNode = DomSearchHelper.getNode(GenericProfileActionScriptInputData.TYPE, node.getChildNodes())
        inputTypeString = DomNodeHelper.getTextNodeValue(actionNode)
        timeNode = DomSearchHelper.getNodeNoThrow(GenericProfileActionScriptInputData.DELAY, node.getChildNodes())
        if timeNode is not None:
            delayString = DomNodeHelper.getTextNodeValue(timeNode)
            self.setTime(int(int(delayString)))
        else:
            self.setTime(0)
        self.setInputRobotInterface(InputRobotFactory.getInstance().get(inputTypeString))
    

    @java_hints(label="str")
    def _constructor1(self, label):
        BasicProfileActionScriptInput._java_defaults(self)
        from ab.java.util.Iterator import Iterator
        from ab.java.util.Set import Set
        from ab.org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        super(BasicProfileActionScriptInput, self).__init__(label)
        BasicProfileActionScriptInput._init_fields(self)
        self.logUtil.putF((self.commonStrings.START if self.commonStrings.START is not None else "null") + (label if label is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
        inputRobotFactory = InputRobotFactory.getInstance()
        hashtable = inputRobotFactory.get()
        set = hashtable.keySet()
        iterator = set.iterator()
        self.setInputRobotInterface(inputRobotFactory.get(iterator.next()))
        self.setTime(0)
    

    def getTime(self):
        return self.time
    

    @java_hints(time="int")
    def setTime(self, time):
        self.time = time
    

    def BasicProfileActionScriptInput_toHashMap(self):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.GenericProfileActionScriptInputData import GenericProfileActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.GenericProfileActionScriptInputData import GenericProfileActionScriptInputData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(GenericProfileActionScriptInputData.TYPE, self.getInputRobotInterface().getName())
        hashMap.put(GenericProfileActionScriptInputData.DELAY, java_str(self.getTime()))
        self.logUtil.putF("HashMap: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "toHashMap()")
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.GenericProfileActionScriptInputData import GenericProfileActionScriptInputData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = getattr(ModDomHelper, "createNodeWithValueNodes_j3_1", ModDomHelper.createNodeWithValueNodes)(document, GenericProfileActionScriptInputData.NAME, self.BasicProfileActionScriptInput_toHashMap())
        return node
    

    @java_hints(inputRobotInterface="InputRobotInterface")
    def setInputRobotInterface(self, inputRobotInterface):
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        self.inputRobotInterface = inputRobotInterface
    

    def getInputRobotInterface(self):
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        return self.inputRobotInterface
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringBuffer.append(java_super_call(super(BasicProfileActionScriptInput, self), "toString"))
        stringBuffer.append(" Input Type: ")
        if self.getInputRobotInterface() is not None:
            stringBuffer.append(self.getInputRobotInterface().getName())
        else:
            stringBuffer.append(StringUtil.getInstance().NULL_STRING)
        stringBuffer.append(" Time: ")
        stringBuffer.appendlong(self.getTime())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from java.util.HashMap import HashMap
# from java.util.Iterator import Iterator
# from java.util.Set import Set
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
# from org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


