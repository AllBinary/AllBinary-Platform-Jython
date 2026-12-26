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
# package org.allbinary.logic.communication.log.config

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class LogConfig(object):

    def _init_fields(self):
        if "isEnabled_field" not in vars(self): self.isEnabled_field = False
        if "name" not in vars(self): self.name = None
        if "description" not in vars(self): self.description = None
        if "path" not in vars(self): self.path = None
        if "fileName" not in vars(self): self.fileName = None

    def __init__(self, *args):
        if len(args) == 4:
            LogConfig._constructor4(self, *args)
        elif len(args) == 1:
            LogConfig._constructor1(self, *args)
    

    @java_hints(aName="str", aDescription="str", aPath="str", aFileName="str")
    def _constructor4(self, aName, aDescription, aPath, aFileName):
        LogConfig._init_fields(self)
        self.isEnabled_field = False
        self.name = aName
        self.description = aDescription
        self.path = aPath
        self.fileName = aFileName
    

    @java_hints(node="Node")
    def _constructor1(self, node):
        from ab.org.allbinary.logic.communication.log.config.LogConfigData import LogConfigData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.java.bool.BooleanUtil import BooleanUtil
        from ab.org.w3c.dom.Node import Node
        LogConfig._init_fields(self)
        enabledValueNode = DomSearchHelper.getNode(EntryData.getInstance().ENABLE, node.getChildNodes())
        isEnabledString = DomNodeHelper.getTextNodeValue(enabledValueNode)
        self.isEnabled_field = BooleanUtil.getInstance().getFromString(isEnabledString)
        logConfigData = LogConfigData.getInstance()
        nameValueNode = DomSearchHelper.getNode(logConfigData.NAME, node.getChildNodes())
        self.name = DomNodeHelper.getTextNodeValue(nameValueNode)
        descriptionValueNode = DomSearchHelper.getNode(logConfigData.DESCRIPTION, node.getChildNodes())
        self.description = DomNodeHelper.getTextNodeValue(descriptionValueNode)
        fileValueNode = DomSearchHelper.getNode(logConfigData.FILE, node.getChildNodes())
        self.fileName = DomNodeHelper.getTextNodeValue(fileValueNode)
    

    def getName(self):
        return self.name
    

    def isEnabled(self):
        return self.isEnabled_field
    

    def enable(self):
        self.isEnabled_field = True
    

    def disable(self):
        self.isEnabled_field = False
    

    def getDescription(self):
        return self.description
    

    def getFileName(self):
        return self.fileName
    

    @java_hints(value="str")
    def setName(self, value):
        self.name = value
    

    @java_hints(value="str")
    def setDescription(self, value):
        self.description = value
    

    @java_hints(value="str")
    def setPath(self, value):
        self.path = value
    

    @java_hints(value="str")
    def setFileName(self, value):
        self.fileName = value
    

    # throws Exception
    def getDoc(self):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.AbFileLocalInputStream import AbFileLocalInputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.w3c.dom.Document import Document
        stringBuffer = StringMaker()
        stringBuffer.append(URLGLOBALS.getWebappPath())
        stringBuffer.append(PATH_GLOBALS.getInstance().INIT_PATH)
        stringBuffer.append(self.getFileName())
        file = AbFile.createAbFile(unicode(stringBuffer))
        document = getattr(DomDocumentHelper, "create_j1_1", DomDocumentHelper.create)(AbFileLocalInputStream(file))
        return document
    

    # throws Exception
    def getTypeVector(self):
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigType import LogConfigType
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeData import LogConfigTypeData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypesData import LogConfigTypesData
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        logKeyVector = BasicArrayListD()
        document = self.getDoc()
        logConfigTypesNodeList = document.getElementsByTagName(LogConfigTypesData.getInstance().NAME)
        logConfigTypesNode = logConfigTypesNodeList.item(0)
        logConfigTypeNodeVector = DomSearchHelper.getAllNodes(LogConfigTypeData.getInstance().NAME, logConfigTypesNode.getChildNodes())
        size = logConfigTypeNodeVector.size()
        for i in range(0, size):
            node = logConfigTypeNodeVector.get(i)
            logType = LogConfigTypes.getInstance(node)
            logKeyVector.add(logType)
        return logKeyVector
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.config.type.LogConfigType import LogConfigType
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeData import LogConfigTypeData
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.communication.log.config.type.LogConfigTypesData import LogConfigTypesData
# from org.allbinary.logic.io.AbFileLocalInputStream import AbFileLocalInputStream
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.java.bool.BooleanUtil import BooleanUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


