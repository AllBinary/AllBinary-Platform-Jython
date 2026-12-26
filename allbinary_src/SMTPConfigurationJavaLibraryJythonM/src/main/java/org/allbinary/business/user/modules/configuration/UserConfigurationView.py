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
# package org.allbinary.business.user.modules.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class UserConfigurationView(DomNodeInterface):

    def _init_fields(self):
        if "userConfigurationInterface" not in vars(self): self.userConfigurationInterface = None

    def __init__(self, *args):
        if len(args) == 1:
            UserConfigurationView.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            UserConfigurationView._constructor1_1(self, *args)
        else:
            UserConfigurationView._constructor1_2(self, *args)
    

    @java_hints(node="Node")
    def _constructor1_1(self, node):
        from ab.org.allbinary.business.user.modules.configuration.UserConfiguration import UserConfiguration
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.time.created.TimeCreatedView import TimeCreatedView
        from ab.org.allbinary.business.time.modified.TimeLastModifiedView import TimeLastModifiedView
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationData import UserEmailConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationInterface import UserEmailConfigurationInterface
        from ab.org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationView import UserEmailConfigurationView
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        UserConfigurationView._init_fields(self)
        self.userConfigurationInterface = UserConfiguration()
        childNodeList = node.getChildNodes()
        emailConfigurationNode = DomSearchHelper.getNode(UserEmailConfigurationData.NAME, childNodeList)
        userEmailConfigurationView = UserEmailConfigurationView(emailConfigurationNode)
        userEmailConfigurationInterface = userEmailConfigurationView.getEmailConfigurationInterface()
        self.userConfigurationInterface.setUserEmailConfigurationInterface(userEmailConfigurationInterface)
        timeCreatedNode = DomSearchHelper.getNode(EntryData.getInstance().TIMECREATED, childNodeList)
        timeCreatedView = TimeCreatedView(timeCreatedNode)
        self.userConfigurationInterface.setTimeCreated(timeCreatedView.getTimeCreated())
        timeLastModifiedNode = DomSearchHelper.getNode(EntryData.getInstance().LASTMODIFIED, childNodeList)
        timeLastModifiedView = TimeLastModifiedView(timeLastModifiedNode)
        self.userConfigurationInterface.setTimeLastModified(timeLastModifiedView.getTimeLastModified())
    

    @java_hints(userConfigurationInterface="UserConfigurationInterface")
    def _constructor1_2(self, userConfigurationInterface):
        UserConfigurationView._init_fields(self)
        self.userConfigurationInterface = userConfigurationInterface
    

    def getUserConfigurationInterface(self):
        return self.userConfigurationInterface
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationData import UserConfigurationData
        from ab.org.allbinary.business.time.created.TimeCreatedView import TimeCreatedView
        from ab.org.allbinary.business.time.modified.TimeLastModifiedView import TimeLastModifiedView
        from ab.org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationView import UserEmailConfigurationView
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(UserConfigurationData.NAME)
        userEmailConfigurationView = UserEmailConfigurationView(self.userConfigurationInterface.getUserEmailConfigurationInterface())
        node.appendChild(userEmailConfigurationView.toXmlNode(document))
        timeCreatedView = TimeCreatedView(self.userConfigurationInterface.getTimeCreated())
        node.appendChild(timeCreatedView.toXmlNode(document))
        timeLastModifiedView = TimeLastModifiedView(self.userConfigurationInterface.getTimeLastModified())
        node.appendChild(timeLastModifiedView.toXmlNode(document))
        return node
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.time.created.TimeCreatedView import TimeCreatedView
# from org.allbinary.business.time.modified.TimeLastModifiedView import TimeLastModifiedView
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationData import UserEmailConfigurationData
# from org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationInterface import UserEmailConfigurationInterface
# from org.allbinary.logic.communication.smtp.configuration.user.UserEmailConfigurationView import UserEmailConfigurationView
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


