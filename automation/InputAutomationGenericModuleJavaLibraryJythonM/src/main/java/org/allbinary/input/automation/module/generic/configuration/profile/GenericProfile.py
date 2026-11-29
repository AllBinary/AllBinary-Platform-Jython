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
        self.logUtil.putF("Name: " + self.getName() + " Child Nodes: " + unicode(nodeList.getLength()), self, "Contructor")
        for index in range(0, nodeList.getLength()):
            profileNode = nodeList.item(index)
            if profileNode.getNodeName().compareTo(GenericProfileDataWorkerData.NAME) == 0:
                genericProfileDataWorkerType = GenericProfileDataWorkerType.getInstance(profileNode)
                self.logUtil.putF("Adding GenericProfileDataWorkerType: " + unicode(genericProfileDataWorkerType), self, "Contructor")
                self.vector.add(genericProfileDataWorkerType)
    

    def _constructor1_2(self, name):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        GenericProfile._init_fields(self)
        self.setName(name)
        self.vector = BasicArrayListD()
    

    def getGenericProfileDataWorkerTypeVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.vector
    

    def add(self, genericProfileDataWorkerType):
        if not (self.vector.contains(genericProfileDataWorkerType)):
            self.vector.add(genericProfileDataWorkerType)
    

    def remove(self, genericProfileDataWorkerType):
        self.vector.remove(genericProfileDataWorkerType)
    

    # throws Exception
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
    

    def setName(self, name):
        self.name = name
    

    def getGenericProfileActions(self):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActions import GenericProfileActions
        return self.genericProfileActions
    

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


