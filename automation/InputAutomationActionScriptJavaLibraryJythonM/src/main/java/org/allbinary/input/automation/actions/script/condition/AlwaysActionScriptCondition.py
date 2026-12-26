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
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.automation.actions.script.condition.BasicProfileActionScriptCondition import BasicProfileActionScriptCondition
from ab.org.allbinary.input.automation.actions.script.condition.AlwaysActionScriptConditionInterface import AlwaysActionScriptConditionInterface


@java_inherited_overloads
class AlwaysActionScriptCondition(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicProfileActionScriptCondition, AlwaysActionScriptConditionInterface))
    NAME = "Always On/Off"
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("alwaysActionScriptConditionJPanel", None)
        vars(self).setdefault("isOn", False)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "alwaysActionScriptConditionJPanel" not in vars(self): self.alwaysActionScriptConditionJPanel = None
        if "isOn" not in vars(self): self.isOn = False

    def __init__(self, *args):
        if len(args) == 1:
            AlwaysActionScriptCondition._constructor1(self, *args)
        elif len(args) == 0:
            AlwaysActionScriptCondition._constructor0(self, *args)
    

    @java_hints(node="Node")
    def _constructor1(self, node):
        AlwaysActionScriptCondition._java_defaults(self)
        from ab.org.allbinary.input.automation.actions.script.condition.AlwaysActionScriptConditionData import AlwaysActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.AlwaysActionScriptConditionData import AlwaysActionScriptConditionData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        super(AlwaysActionScriptCondition, self).__init__(AlwaysActionScriptCondition.NAME, node)
        AlwaysActionScriptCondition._init_fields(self)
        actionNode = DomSearchHelper.getNode(AlwaysActionScriptConditionData.NAME, node.getChildNodes())
        if actionNode is not None:
            nodeList = actionNode.getChildNodes()
            for index in range(0, nodeList.getLength()):
                childNode = nodeList.item(index)
                if java_compare_to(childNode.getNodeName(), AlwaysActionScriptConditionData.IS_ON) == 0:
                    booleanString = DomNodeHelper.getTextNodeValue(childNode)
                    self.setIsOn(booleanString)
                else:
                    raise Exception("Action Script Condition Unknown Node")
        else:
            raise Exception("Action Script Condition Node Null")
        self.init()
    

    def _constructor0(self):
        AlwaysActionScriptCondition._java_defaults(self)
        super(AlwaysActionScriptCondition, self).__init__(AlwaysActionScriptCondition.NAME)
        AlwaysActionScriptCondition._init_fields(self)
        self.init()
    

    def init(self):
        from ab.org.allbinary.input.automation.actions.script.condition.AlwaysActionScriptConditionJPanel import AlwaysActionScriptConditionJPanel
        self.alwaysActionScriptConditionJPanel = AlwaysActionScriptConditionJPanel(self)
    

    def isIsOn(self):
        return self.isOn
    

    @java_hints(isOn="bool")
    def setIsOn(self, isOn):
        self.isOn = isOn
    

    def showDialog(self):
        self.alwaysActionScriptConditionJPanel.getAlwaysActionJDialog().setVisible(True)
    

    def toHashMap(self):
        from ab.org.allbinary.input.automation.actions.script.condition.AlwaysActionScriptConditionData import AlwaysActionScriptConditionData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(AlwaysActionScriptConditionData.IS_ON, java_str(java_predicate(self, "isIsOn")))
        self.logUtil.putF("HashMap: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "toHashMap()")
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.actions.script.condition.AlwaysActionScriptConditionData import AlwaysActionScriptConditionData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = java_super_call(super(AlwaysActionScriptCondition, self), "toXmlNode", document)
        node.appendChild(getattr(ModDomHelper, "createNodeWithValueNodes_j3_1", ModDomHelper.createNodeWithValueNodes)(document, AlwaysActionScriptConditionData.NAME, self.toHashMap()))
        return node
    

    # throws Exception
    @java_hints(frame="int")
    def shouldProcess(self, frame):
        if java_predicate(self, "isIsOn"):
            return java_super_call(super(AlwaysActionScriptCondition, self), "shouldProcess", frame)
        return False
    

    def log(self):
        self.logUtil.putF("Is On: " + java_str(java_predicate(self, "isIsOn")), self, "log")
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


