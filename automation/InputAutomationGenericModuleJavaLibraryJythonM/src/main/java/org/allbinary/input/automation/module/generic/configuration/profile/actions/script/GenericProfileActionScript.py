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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
# from javax.swing.tree.DefaultMutableTreeNode import DefaultMutableTreeNode
from ab.org.allbinary.input.automation.actions.script.ProfileActionScriptNodeInterface import ProfileActionScriptNodeInterface


@java_inherited_overloads
class GenericProfileActionScript(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(DefaultMutableTreeNode, ProfileActionScriptNodeInterface))
    NAME = "Root"
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("genericProfileActionJPanel", None)
        vars(self).setdefault("profileActionConditionInterfaceVector", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "genericProfileActionJPanel" not in vars(self): self.genericProfileActionJPanel = None
        if "profileActionConditionInterfaceVector" not in vars(self): self.profileActionConditionInterfaceVector = None

    def __init__(self, *args):
        if len(args) == 2:
            GenericProfileActionScript._constructor2(self, *args)
        elif len(args) == 1:
            GenericProfileActionScript._constructor1(self, *args)
    

    @java_hints(genericProfileActionJPanel="GenericProfileActionJPanel", node="Node")
    def _constructor2(self, genericProfileActionJPanel, node):
        GenericProfileActionScript._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.input.automation.actions.script.condition.ProfileActionScriptConditionFactory import ProfileActionScriptConditionFactory
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionData import GenericProfileActionData
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionJPanel import GenericProfileActionJPanel
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        super(GenericProfileActionScript, self).__init__(GenericProfileActionScript.NAME)
        GenericProfileActionScript._init_fields(self)
        self.genericProfileActionJPanel = genericProfileActionJPanel
        self.setProfileActionConditionInterfaceVector(BasicArrayListD())
        actionScriptNode = DomSearchHelper.getNode(GenericProfileActionData.SCRIPT, node.getChildNodes())
        if actionScriptNode is not None:
            nodeList = actionScriptNode.getChildNodes()
            index = 0
            while index < nodeList.getLength():
                actionConditionNode = nodeList.item(index)
                if actionConditionNode.getNodeType() == Node.ELEMENT_NODE:
                    self.addCondition(ProfileActionScriptConditionFactory.getInstance(actionConditionNode))
                index += 1
        else:
            raise Exception("Profile Action Script Node Null")
    

    @java_hints(genericProfileActionJPanel="GenericProfileActionJPanel")
    def _constructor1(self, genericProfileActionJPanel):
        GenericProfileActionScript._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionJPanel import GenericProfileActionJPanel
        super(GenericProfileActionScript, self).__init__()
        GenericProfileActionScript._init_fields(self)
        self.genericProfileActionJPanel = genericProfileActionJPanel
        self.setProfileActionConditionInterfaceVector(BasicArrayListD())
    

    @java_hints(profileActionScriptNodeInterface="ProfileActionScriptNodeInterface")
    def addCondition(self, profileActionScriptNodeInterface):
        self.logUtil.putF(self.commonStrings.START, self, "addCondition")
        self.getProfileActionConditionInterfaceVector().add(profileActionScriptNodeInterface)
        self.add(profileActionScriptNodeInterface)
    

    @java_hints(profileActionScriptNodeInterface="ProfileActionScriptNodeInterface")
    def removeCondition(self, profileActionScriptNodeInterface):
        self.logUtil.putF(self.commonStrings.START, self, "removeCondition")
        self.getProfileActionConditionInterfaceVector().remove(profileActionScriptNodeInterface)
        self.remove(profileActionScriptNodeInterface)
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        self.logUtil.putF("HashMap: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "toHashMap()")
        return hashMap
    

    def getProfileActionConditionInterfaceVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.profileActionConditionInterfaceVector
    

    @java_hints(profileActionConditionInterfaceVector="BasicArrayList")
    def setProfileActionConditionInterfaceVector(self, profileActionConditionInterfaceVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.profileActionConditionInterfaceVector = profileActionConditionInterfaceVector
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.input.automation.actions.script.condition.ProfileActionScriptConditionInterface import ProfileActionScriptConditionInterface
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionData import GenericProfileActionData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(GenericProfileActionData.SCRIPT)
        vector = self.getProfileActionConditionInterfaceVector()
        size = vector.size()
        for index in range(0, size):
            profileActionConditionInterface = vector.get(index)
            node.appendChild(profileActionConditionInterface.toXmlNode(document))
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.input.automation.actions.script.condition.ProfileActionScriptConditionFactory import ProfileActionScriptConditionFactory
# from org.allbinary.input.automation.actions.script.condition.ProfileActionScriptConditionInterface import ProfileActionScriptConditionInterface
# from org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionData import GenericProfileActionData
# from org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionJPanel import GenericProfileActionJPanel
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


