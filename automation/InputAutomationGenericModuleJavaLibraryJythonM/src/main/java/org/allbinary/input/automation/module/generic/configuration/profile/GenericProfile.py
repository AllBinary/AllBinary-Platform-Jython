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
# package org.allbinary.input.automation.module.generic.configuration.profile

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class GenericProfile(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "name" not in vars(self): self.name = None
        if "vector" not in vars(self): self.vector = None
        if "genericProfileActions" not in vars(self): self.genericProfileActions = None

    def __init__(self, *args):
        if len(args) == 1:
            GenericProfile.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            GenericProfile._constructor1_1(self, *args)
        else:
            GenericProfile._constructor1_2(self, *args)
    

    @java_hints(node="Node")
    def _constructor1_1(self, node):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileDataWorkerData import GenericProfileDataWorkerData
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileDataWorkerType import GenericProfileDataWorkerType
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        GenericProfile._init_fields(self)
        self.setName(DomNodeHelper.getTextNodeValue(node))
        self.vector = BasicArrayListD()
        nodeList = node.getChildNodes()
        self.logUtil.putF("Name: " + (_js if [_js for _js in (self.getName(),)][0] is not None else "null") + " Child Nodes: " + java_str(nodeList.getLength()), self, "Contructor")
        index = 0
        while index < nodeList.getLength():
            profileNode = nodeList.item(index)
            if java_compare_to(profileNode.getNodeName(), GenericProfileDataWorkerData.NAME) == 0:
                genericProfileDataWorkerType = GenericProfileDataWorkerType.getInstance(profileNode)
                self.logUtil.putF("Adding GenericProfileDataWorkerType: " + (_js if [_js for _js in (unicode(genericProfileDataWorkerType),)][0] is not None else "null"), self, "Contructor")
                self.vector.add(genericProfileDataWorkerType)
            index += 1
    

    @java_hints(name="str")
    def _constructor1_2(self, name):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        GenericProfile._init_fields(self)
        self.setName(name)
        self.vector = BasicArrayListD()
    

    def getGenericProfileDataWorkerTypeVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.vector
    

    @java_hints(genericProfileDataWorkerType="GenericProfileDataWorkerType")
    def add(self, genericProfileDataWorkerType):
        if not (self.vector.contains(genericProfileDataWorkerType)):
            self.vector.add(genericProfileDataWorkerType)
    

    @java_hints(genericProfileDataWorkerType="GenericProfileDataWorkerType")
    def remove(self, genericProfileDataWorkerType):
        self.vector.remove(genericProfileDataWorkerType)
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileData import GenericProfileData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = ModDomHelper.createTextNode(document, GenericProfileData.NAME, self.name)
        size = self.vector.size()
        for index in range(0, size):
            genericProfileDataWorkerType = self.vector.get(index)
            node.appendChild(genericProfileDataWorkerType.toXmlNode(document))
        return node
    

    def getName(self):
        return self.name
    

    @java_hints(name="str")
    def setName(self, name):
        self.name = name
    

    def getGenericProfileActions(self):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActions import GenericProfileActions
        return self.genericProfileActions
    

    @java_hints(genericProfileActions="GenericProfileActions")
    def setGenericProfileActions(self, genericProfileActions):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActions import GenericProfileActions
        self.genericProfileActions = genericProfileActions
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActions import GenericProfileActions
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


