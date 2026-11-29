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
# package org.allbinary.input.automation.module.configuration

from __future__ import absolute_import, division, print_function, unicode_literals



class InputAutomationModuleConfigurations(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "hashMap" not in vars(self): self.hashMap = None

    def __init__(self, *args):
        if len(args) == 2:
            InputAutomationModuleConfigurations.__jconstructor2(self, *args)
        elif len(args) == 1:
            InputAutomationModuleConfigurations._constructor1(self, *args)
        elif len(args) == 0:
            InputAutomationModuleConfigurations._constructor0(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or any(base.__name__ == "AbeClientInformationInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "File" for base in type(args[1]).__mro__)):
            InputAutomationModuleConfigurations._constructor2_1(self, *args)
        else:
            InputAutomationModuleConfigurations._constructor2_2(self, *args)
    

    def _constructor2_1(self, abeClientInformation, file):
        from ab.org.allbinary.input.automation.module.configuration.InputAutomationModuleConfiguration import InputAutomationModuleConfiguration
        from ab.java.io.File import File
        from ab.java.io.FileInputStream import FileInputStream
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.input.automation.module.InputAutomationModuleData import InputAutomationModuleData
        from ab.org.allbinary.input.automation.module.NewInputAutomationModulesData import NewInputAutomationModulesData
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        InputAutomationModuleConfigurations._init_fields(self)
        self.setHashMap(HashMap())
        bytes = [0] * (100000)
        idFile = FileInputStream(file)
        length = idFile.read(bytes)
        data = bytes(bytes).decode()
        endIndex = data.rfind('>')
        document = DomDocumentHelper.create(data[0:endIndex + 1])
        nodeList = document.getElementsByTagName(NewInputAutomationModulesData.NAME)
        if nodeList.getLength() > 0:
            nameNodeList = document.getElementsByTagName(InputAutomationModuleData.NAME)
            self.logUtil.putF("Number Of Module(s) Specified: " + unicode(nameNodeList.getLength()), self, "Contructor")
            for index in range(0, nameNodeList.getLength()):
                node = nameNodeList.item(index)
                self.add(InputAutomationModuleConfiguration(abeClientInformation, node))
    

    def _constructor2_2(self, abeClientInformation, document):
        from ab.org.allbinary.input.automation.module.configuration.InputAutomationModuleConfiguration import InputAutomationModuleConfiguration
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.input.automation.module.InputAutomationModuleData import InputAutomationModuleData
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        InputAutomationModuleConfigurations._init_fields(self)
        self.setHashMap(HashMap())
        nameNodeList = document.getElementsByTagName(InputAutomationModuleData.NAME)
        self.logUtil.putF("Number Of Module(s) Specified: " + unicode(nameNodeList.getLength()), self, "Contructor")
        for index in range(0, nameNodeList.getLength()):
            node = nameNodeList.item(index)
            self.add(InputAutomationModuleConfiguration(abeClientInformation, node))
    

    def _constructor1(self, inputAutomationModuleConfigurationList):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.List import List
        InputAutomationModuleConfigurations._init_fields(self)
        self.setHashMap(HashMap())
        size = inputAutomationModuleConfigurationList.size()
        inputAutomationModuleConfiguration = None
        for index in range(0, size):
            inputAutomationModuleConfiguration = inputAutomationModuleConfigurationList.get(index)
            self.add(inputAutomationModuleConfiguration)
    

    def _constructor0(self):
        from ab.java.util.HashMap import HashMap
        InputAutomationModuleConfigurations._init_fields(self)
        self.setHashMap(HashMap())
    

    def add(self, inputAutomationModuleConfiguration):
        self.getHashMap().put(inputAutomationModuleConfiguration.getClassName(), inputAutomationModuleConfiguration)
    

    def remove(self, inputAutomationModuleConfiguration):
        self.getHashMap().remove(inputAutomationModuleConfiguration.getClassName())
    

    def getHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.hashMap
    

    def setHashMap(self, hashMap):
        from ab.java.util.HashMap import HashMap
        self.hashMap = hashMap
# from java.io.File import File
# from java.io.FileInputStream import FileInputStream
# from java.util.HashMap import HashMap
# from java.util.List import List
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.input.automation.module.InputAutomationModuleData import InputAutomationModuleData
# from org.allbinary.input.automation.module.NewInputAutomationModulesData import NewInputAutomationModulesData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


