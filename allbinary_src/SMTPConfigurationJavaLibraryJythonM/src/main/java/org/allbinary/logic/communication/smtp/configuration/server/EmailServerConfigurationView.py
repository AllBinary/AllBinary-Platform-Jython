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
# package org.allbinary.logic.communication.smtp.configuration.server

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class EmailServerConfigurationView(DomNodeInterface):

    def _init_fields(self):
        if "emailServerConfigurationInterface" not in vars(self): self.emailServerConfigurationInterface = None

    def __init__(self, *args):
        if len(args) == 1:
            EmailServerConfigurationView.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            EmailServerConfigurationView._constructor1_1(self, *args)
        else:
            EmailServerConfigurationView._constructor1_2(self, *args)
    

    @java_hints(node="Node")
    def _constructor1_1(self, node):
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfiguration import EmailServerConfiguration
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        EmailServerConfigurationView._init_fields(self)
        childNodeList = node.getChildNodes()
        server = DomNodeHelper.getTextNodeValue(EmailServerConfigurationData.SERVER, childNodeList)
        accountName = DomNodeHelper.getTextNodeValue(EmailServerConfigurationData.ACCOUNT, childNodeList)
        password = DomNodeHelper.getTextNodeValue(EmailServerConfigurationData.PASSWORD, childNodeList)
        self.emailServerConfigurationInterface = EmailServerConfiguration(accountName, password, server)
    

    @java_hints(emailServerConfigurationInterface="EmailServerConfigurationInterface")
    def _constructor1_2(self, emailServerConfigurationInterface):
        EmailServerConfigurationView._init_fields(self)
        self.emailServerConfigurationInterface = emailServerConfigurationInterface
    

    def getEmailConfigurationInterface(self):
        return self.emailServerConfigurationInterface
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationMapping import EmailServerConfigurationMapping
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        emailConfigurationMapping = EmailServerConfigurationMapping(self.emailServerConfigurationInterface)
        hashMap = emailConfigurationMapping.toHashMap()
        node = getattr(ModDomHelper, "createNodeWithValueNodes_j3_1", ModDomHelper.createNodeWithValueNodes)(document, EmailServerConfigurationData.NAME, hashMap)
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


