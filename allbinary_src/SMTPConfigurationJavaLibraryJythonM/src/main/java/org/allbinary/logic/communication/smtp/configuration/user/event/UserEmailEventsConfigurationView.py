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
# package org.allbinary.logic.communication.smtp.configuration.user.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class UserEmailEventsConfigurationView(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "userEmailEventsConfigurationInterface" not in vars(self): self.userEmailEventsConfigurationInterface = None

    def __init__(self, *args):
        if len(args) == 1:
            UserEmailEventsConfigurationView.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            UserEmailEventsConfigurationView._constructor1_1(self, *args)
        else:
            UserEmailEventsConfigurationView._constructor1_2(self, *args)
    

    @java_hints(node="Node")
    def _constructor1_1(self, node):
        from ab.org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventsConfiguration import UserEmailEventsConfiguration
        from ab.org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventConfigurationData import UserEmailEventConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventConfigurationView import UserEmailEventConfigurationView
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        UserEmailEventsConfigurationView._init_fields(self)
        self.userEmailEventsConfigurationInterface = UserEmailEventsConfiguration()
        childNodeList = node.getChildNodes()
        emailEventConfigurationNodeVector = DomSearchHelper.getAllNodesNoThrow(UserEmailEventConfigurationData.NAME, childNodeList)
        size = emailEventConfigurationNodeVector.size()
        for index in range(0, size):
            userEmailConfigurationNode = emailEventConfigurationNodeVector.get(index)
            userEmailEventConfigurationView = UserEmailEventConfigurationView(userEmailConfigurationNode)
            self.userEmailEventsConfigurationInterface.addUserEmailEventConfiguration(userEmailEventConfigurationView.getUserEmailEventConfigurationInterface())
    

    @java_hints(userEmailEventsConfigurationInterface="UserEmailEventsConfigurationInterface")
    def _constructor1_2(self, userEmailEventsConfigurationInterface):
        UserEmailEventsConfigurationView._init_fields(self)
        self.userEmailEventsConfigurationInterface = userEmailEventsConfigurationInterface
    

    def getUserEmailEventsConfigurationInterface(self):
        return self.userEmailEventsConfigurationInterface
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventsConfigurationMapping import UserEmailEventsConfigurationMapping
        from ab.org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventsConfigurationData import UserEmailEventsConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventConfigurationView import UserEmailEventConfigurationView
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        userEmailConfigurationMapping = UserEmailEventsConfigurationMapping(self.userEmailEventsConfigurationInterface)
        node = document.createElement(UserEmailEventsConfigurationData.NAME)
        emailEventHashMap = self.getUserEmailEventsConfigurationInterface().getEventConfigurationHashMap()
        set = emailEventHashMap.keySet()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            self.logUtil.putF("Number Of Email Events Specified in file: " + unicode(set.size()), self, self.commonStrings.CONSTRUCTOR)
        eventNameArray = set.toArray()
        size = len(eventNameArray)
        for index in range(0, size):
            eventName = eventNameArray[index]
            userEmailEventsConfigurationInterface = emailEventHashMap.get(eventName)
            userEmailEventConfigurationView = UserEmailEventConfigurationView(userEmailEventsConfigurationInterface)
            node.appendChild(userEmailEventConfigurationView.toXmlNode(document))
        return node
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


