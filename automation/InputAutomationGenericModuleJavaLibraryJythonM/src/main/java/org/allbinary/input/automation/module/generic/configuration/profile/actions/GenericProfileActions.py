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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.data.tree.dom.document.mapping.DomDocumentMappingInterface import DomDocumentMappingInterface


class GenericProfileActions(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(DomNodeInterface, DomDocumentMappingInterface))
    DEFAULT_PROFILE_ACTIONS_PATH = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.file.CommonDataFileStrings import CommonDataFileStrings
        self.logUtil = LogUtil.getInstance()
        self.commonFileStrings = CommonDataFileStrings.getInstance()
        if "name" not in vars(self): self.name = None
        if "genericProfileActionsJPanel" not in vars(self): self.genericProfileActionsJPanel = None
        if "actionsDefaultListModelHelper" not in vars(self): self.actionsDefaultListModelHelper = None
        if "hashMap" not in vars(self): self.hashMap = None

    def __init__(self, *args):
        if len(args) == 2:
            GenericProfileActions._constructor2(self, *args)
        elif len(args) == 3:
            GenericProfileActions.__jconstructor3(self, *args)

    def __jconstructor3(self, *args):
        if True and (args[0] is None or any(base.__name__ == "GenericProfileActionsJPanel" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbPath" for base in type(args[1]).__mro__)) and (args[2] is None or isinstance(args[2], basestring)):
            GenericProfileActions._constructor3_1(self, *args)
        else:
            GenericProfileActions._constructor3_2(self, *args)
    

    def _constructor2(self, genericProfileActionsJPanel, name):
        GenericProfileActions._init_fields(self)
        self.setName(name)
        self.init(genericProfileActionsJPanel)
        self.load()
    

    def _constructor3_1(self, genericProfileActionsJPanel, abPath, name):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        GenericProfileActions._init_fields(self)
        self.setName(name)
        self.init(genericProfileActionsJPanel)
        self.load()
    

    def _constructor3_2(self, genericProfileActionsJPanel, fileInputStream, name):
        from ab.java.io.FileInputStream import FileInputStream
        GenericProfileActions._init_fields(self)
        self.setName(name)
        self.init(genericProfileActionsJPanel)
        self.fileInit(fileInputStream)
    

    # throws Exception
    def init(self, genericProfileActionsJPanel):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.input.automation.module.DefaultListModelHelper import DefaultListModelHelper
        self.setGenericProfileActionsJPanel(genericProfileActionsJPanel)
        self.actionsDefaultListModelHelper = DefaultListModelHelper()
        self.setHashMap(HashMap())
    

    # throws Exception
    def save(self):
        from ab.java.io.DataOutputStream import DataOutputStream
        from ab.java.io.FileOutputStream import FileOutputStream
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        idFile = FileOutputStream(unicode(GenericProfileActions.DEFAULT_PROFILE_ACTIONS_PATH) + self.getName() + unicode(self.commonFileStrings._XML))
        idOutData = DataOutputStream(idFile)
        idOutData.writeBytes(XmlDocumentHelper.toString(self.toXmlDoc()))
    

    def getFile(self, name):
        from ab.java.io.File import File
        fileName = GenericProfileActions.DEFAULT_PROFILE_ACTIONS_PATH + name + unicode(self.commonFileStrings._XML)
        return File(fileName)
    

    # throws Exception
    def load(self):
        from ab.java.io.File import File
        from ab.java.io.FileInputStream import FileInputStream
        file = self.getFile(self.getName())
        if java_predicate(file, "isFile"):
            idFile = FileInputStream(file)
            self.fileInit(idFile)
        else:
            self.logUtil.putF("No Profile: " + unicode(file.getAbsolutePath()), self, "Contructor")
    

    # throws Exception
    def fileInit(self, fileInputStream):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionsData import GenericProfileActionsData
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionData import GenericProfileActionData
        from ab.java.io.FileInputStream import FileInputStream
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        bytes = [0] * (100000)
        length = fileInputStream.read(bytes)
        data = bytes(bytes).decode()
        endIndex = data.rfind('>')
        document = DomDocumentHelper.create(data[0:endIndex + 1])
        nameNodeList = document.getElementsByTagName(GenericProfileActionsData.NAME)
        self.logUtil.putF("Number Of Profiles Specified: " + unicode(nameNodeList.getLength()), self, "Contructor")
        for index in range(0, nameNodeList.getLength()):
            node = nameNodeList.item(index)
            nodeList = node.getChildNodes()
            if nodeList is not None:
                self.initActions(nodeList)
            else:
                raise Exception(unicode(GenericProfileActionData.NAME) + " Name Node Node Children")
        self.logUtil.putF("Loaded: " + unicode(self.getHashMap().size()) + " Configuration Profile Action(s)", self, "Contructor")
        self.getDefaultListModelHelper().initDefaultModelList()
    

    # throws Exception
    def initActions(self, nodeList):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionData import GenericProfileActionData
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileAction import GenericProfileAction
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        for index in range(0, nodeList.getLength()):
            actionNode = nodeList.item(index)
            if actionNode is not None:
                genericConfigurationProfileAction = GenericProfileAction(self.getGenericProfileActionsJPanel().getGenericProfileActionJPanel(), actionNode)
                self.getHashMap().put(genericConfigurationProfileAction.getName(), genericConfigurationProfileAction)
                self.getDefaultListModelHelper().add(genericConfigurationProfileAction.getName())
            else:
                raise Exception(unicode(GenericProfileActionData.NAME) + " Node Null")
    

    def getDefaultListModelHelper(self):
        from ab.org.allbinary.input.automation.module.DefaultListModelHelper import DefaultListModelHelper
        return self.actionsDefaultListModelHelper
    

    def getAction(self, string):
        return self.getHashMap().get(string)
    

    # throws Exception
    def add(self, name):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileAction import GenericProfileAction
        genericProfileAction = GenericProfileAction(name)
        self.getHashMap().put(genericProfileAction.getName(), genericProfileAction)
        self.getDefaultListModelHelper().add(genericProfileAction.getName())
        self.getDefaultListModelHelper().initDefaultModelList()
        self.save()
    

    # throws Exception
    def remove(self, name):
        self.getHashMap().remove(name)
        self.getDefaultListModelHelper().remove(name)
        self.getDefaultListModelHelper().initDefaultModelList()
        self.save()
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        self.logUtil.putF("HashMap: " + unicode(hashMap), self, "toHashMap()")
        return hashMap
    

    # throws Exception
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionsData import GenericProfileActionsData
        from ab.java.util.Set import Set
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(GenericProfileActionsData.NAME)
        set = self.getHashMap().keySet()
        actionNameArray = set.toArray()
        size = len(actionNameArray)
        for index in range(0, size):
            nextActionName = actionNameArray[index]
            nextGenericProfileAction = self.getAction(nextActionName)
            node.appendChild(nextGenericProfileAction.toXmlNode(document))
        return node
    

    # throws Exception
    def toXmlDoc(self):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        document = DomDocumentHelper.create()
        node = self.toXmlNode(document)
        document.appendChild(node)
        return document
    

    def getGenericProfileActionsJPanel(self):
        return self.genericProfileActionsJPanel
    

    def setGenericProfileActionsJPanel(self, genericProfileActionsJPanel):
        self.genericProfileActionsJPanel = genericProfileActionsJPanel
    

    def getHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.hashMap
    

    def setHashMap(self, hashMap):
        from ab.java.util.HashMap import HashMap
        self.hashMap = hashMap
    

    def getName(self):
        return self.name
    

    def setName(self, name):
        self.name = name
# from java.io.DataOutputStream import DataOutputStream
# from java.io.File import File
# from java.io.FileInputStream import FileInputStream
# from java.io.FileOutputStream import FileOutputStream
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.input.automation.module.DefaultListModelHelper import DefaultListModelHelper
# from org.allbinary.input.automation.module.generic.configuration.profile.GenericProfiles import GenericProfiles
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.CommonDataFileStrings import CommonDataFileStrings
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


def _GenericProfileActions_DEFAULT_PROFILE_ACTIONS_PATH():
    from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfiles import GenericProfiles
    return unicode(GenericProfiles.DEFAULT_PROFILES_PATH) + "actions/"

lazy_static(GenericProfileActions, "DEFAULT_PROFILE_ACTIONS_PATH", _GenericProfileActions_DEFAULT_PROFILE_ACTIONS_PATH)

