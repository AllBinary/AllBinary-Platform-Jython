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
# package org.allbinary.business.context.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class ContextConfigurationView(DomNodeInterface):

    def _init_fields(self):
        if "contextConfigurationInterface" not in vars(self): self.contextConfigurationInterface = None

    def __init__(self, *args):
        if len(args) == 1:
            ContextConfigurationView.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            ContextConfigurationView._constructor1_1(self, *args)
        else:
            ContextConfigurationView._constructor1_2(self, *args)
    

    @java_hints(node="Node")
    def _constructor1_1(self, node):
        from ab.org.allbinary.business.context.configuration.ContextConfiguration import ContextConfiguration
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationInterface import EmailServerConfigurationInterface
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationView import EmailServerConfigurationView
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        ContextConfigurationView._init_fields(self)
        childNodeList = node.getChildNodes()
        self.contextConfigurationInterface = ContextConfiguration()
        emailConfigurationNode = DomSearchHelper.getNode(EmailServerConfigurationData.NAME, childNodeList)
        emailServerConfigurationView = EmailServerConfigurationView(emailConfigurationNode)
        self.contextConfigurationInterface.setEmailServerConfigurationInterface(emailServerConfigurationView.getEmailConfigurationInterface())
    

    @java_hints(contextConfigurationInterface="ContextConfigurationInterface")
    def _constructor1_2(self, contextConfigurationInterface):
        ContextConfigurationView._init_fields(self)
        self.contextConfigurationInterface = contextConfigurationInterface
    

    def getContextConfigurationInterface(self):
        return self.contextConfigurationInterface
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.context.configuration.ContextConfigurationData import ContextConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationView import EmailServerConfigurationView
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(ContextConfigurationData.getInstance().NAME)
        emailServerConfigurationView = EmailServerConfigurationView(self.getContextConfigurationInterface().getEmailServerConfigurationInterface())
        node.appendChild(emailServerConfigurationView.toXmlNode(document))
        return node
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
# from org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationInterface import EmailServerConfigurationInterface
# from org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationView import EmailServerConfigurationView
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


