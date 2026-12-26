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
# package org.allbinary.logic.communication.ftp.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class FtpConfigurationView(DomNodeInterface):

    def _init_fields(self):
        if "ftpConfigurationInterface" not in vars(self): self.ftpConfigurationInterface = None

    def __init__(self, *args):
        if len(args) == 1:
            FtpConfigurationView.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            FtpConfigurationView._constructor1_1(self, *args)
        else:
            FtpConfigurationView._constructor1_2(self, *args)
    

    @java_hints(node="Node")
    def _constructor1_1(self, node):
        from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfiguration import FtpConfiguration
        from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfigurationData import FtpConfigurationData
        from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfigurationData import FtpConfigurationData
        from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfigurationData import FtpConfigurationData
        from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfigurationData import FtpConfigurationData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        FtpConfigurationView._init_fields(self)
        self.setFtpConfigurationInterface(FtpConfiguration())
        chileNodeList = node.getChildNodes()
        server = DomNodeHelper.getTextNodeValue(FtpConfigurationData.SERVER, chileNodeList)
        self.getFtpConfigurationInterface().setServer(server)
        userName = DomNodeHelper.getTextNodeValue(FtpConfigurationData.USERNAME, chileNodeList)
        self.getFtpConfigurationInterface().setUserName(userName)
        password = DomNodeHelper.getTextNodeValue(FtpConfigurationData.PASSWORD, chileNodeList)
        self.getFtpConfigurationInterface().setPassword(password)
        path = DomNodeHelper.getTextNodeValue(FtpConfigurationData.PATH, chileNodeList)
        self.getFtpConfigurationInterface().setPath(path)
    

    @java_hints(ftpConfigurationInterface="FtpConfigurationInterface")
    def _constructor1_2(self, ftpConfigurationInterface):
        FtpConfigurationView._init_fields(self)
        self.setFtpConfigurationInterface(ftpConfigurationInterface)
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfigurationMapping import FtpConfigurationMapping
        from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfigurationData import FtpConfigurationData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        ftpConfigurationMapping = FtpConfigurationMapping(self.getFtpConfigurationInterface())
        hashMap = ftpConfigurationMapping.toHashMap()
        node = getattr(ModDomHelper, "createNameValueNodes_j3_2", ModDomHelper.createNameValueNodes)(document, FtpConfigurationData.NAME, hashMap)
        return node
    

    def getFtpConfigurationInterface(self):
        return self.ftpConfigurationInterface
    

    @java_hints(ftpConfigurationInterface="FtpConfigurationInterface")
    def setFtpConfigurationInterface(self, ftpConfigurationInterface):
        self.ftpConfigurationInterface = ftpConfigurationInterface
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


