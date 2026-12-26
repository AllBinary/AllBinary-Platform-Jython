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
# package org.allbinary.input.automation.module.generic.configuration.profile.actions

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class GenericProfileAction(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "name" not in vars(self): self.name = None
        if "genericProfileActionScript" not in vars(self): self.genericProfileActionScript = None
        if "genericProfileActionJPanel" not in vars(self): self.genericProfileActionJPanel = None

    def __init__(self, *args):
        if len(args) == 2:
            GenericProfileAction._constructor2(self, *args)
        elif len(args) == 1:
            GenericProfileAction._constructor1(self, *args)
    

    @java_hints(genericProfileActionJPanel="GenericProfileActionJPanel", node="Node")
    def _constructor2(self, genericProfileActionJPanel, node):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionData import GenericProfileActionData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.script.GenericProfileActionScript import GenericProfileActionScript
        from ab.org.w3c.dom.Node import Node
        GenericProfileAction._init_fields(self)
        actionNameNode = DomSearchHelper.getNode(GenericProfileActionData.NAME, node.getChildNodes())
        if actionNameNode is not None:
            self.name = DomNodeHelper.getTextNodeValue(actionNameNode)
        else:
            raise Exception("Profile Action Name Node Null")
        self.setGenericProfileActionScript(GenericProfileActionScript(self.genericProfileActionJPanel, node))
    

    @java_hints(name="str")
    def _constructor1(self, name):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.script.GenericProfileActionScript import GenericProfileActionScript
        GenericProfileAction._init_fields(self)
        self.name = name
        self.setGenericProfileActionScript(GenericProfileActionScript(self.genericProfileActionJPanel))
    

    def getName(self):
        return self.name
    

    @java_hints(name="str")
    def setName(self, name):
        self.name = name
    

    def toHashMap(self):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionData import GenericProfileActionData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(GenericProfileActionData.NAME, self.name)
        self.logUtil.putF("HashMap: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "toHashMap()")
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionData import GenericProfileActionData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = getattr(ModDomHelper, "createNodeWithValueNodes_j3_1", ModDomHelper.createNodeWithValueNodes)(document, GenericProfileActionData.NAME, self.toHashMap())
        node.appendChild(self.getGenericProfileActionScript().toXmlNode(document))
        return node
    

    def getGenericProfileActionScript(self):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.script.GenericProfileActionScript import GenericProfileActionScript
        return self.genericProfileActionScript
    

    @java_hints(genericProfileActionScript="GenericProfileActionScript")
    def setGenericProfileActionScript(self, genericProfileActionScript):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.script.GenericProfileActionScript import GenericProfileActionScript
        self.genericProfileActionScript = genericProfileActionScript
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.input.automation.module.generic.configuration.profile.actions.script.GenericProfileActionScript import GenericProfileActionScript
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


