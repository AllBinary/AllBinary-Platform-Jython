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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventsConfigurationInterface import UserEmailEventsConfigurationInterface


class UserEmailEventsConfiguration(UserEmailEventsConfigurationInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "emailEventHashMap" not in vars(self): self.emailEventHashMap = None

    def __init__(self, *args):
        if len(args) == 0:
            UserEmailEventsConfiguration._constructor0(self, *args)
        elif len(args) == 1:
            UserEmailEventsConfiguration._constructor1(self, *args)
    

    def _constructor0(self):
        UserEmailEventsConfiguration._init_fields(self)
        self.init()
    

    @java_hints(hashMap="HashMap")
    def _constructor1(self, hashMap):
        from ab.java.util.HashMap import HashMap
        UserEmailEventsConfiguration._init_fields(self)
        self.init()
    

    def init(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        self.emailEventHashMap = StdUtil.getInstance().createHashMap()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            self.logUtil.putF(self.commonStrings.CONSTRUCTOR, self, " Constructor")
    

    def getEventConfigurationHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.emailEventHashMap
    

    @java_hints(userEmailEventConfigurationInterface="UserEmailEventConfigurationInterface")
    def addUserEmailEventConfiguration(self, userEmailEventConfigurationInterface):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            self.logUtil.putF("Adding: " + (_js if [_js for _js in (userEmailEventConfigurationInterface.log(),)][0] is not None else "null"), self, "addUserEmailEventConfiguration")
        self.emailEventHashMap.put(userEmailEventConfigurationInterface.getName(), userEmailEventConfigurationInterface)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", userEmailEventNameData="UserEmailEventNameData", userInterface="UserInterface")
    def getEventListener(self, abeClientInformation, userEmailEventNameData, userInterface):
        from ab.org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventListenerFactory import UserEmailEventListenerFactory
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        userEmailEventConfigurationInterface = self.emailEventHashMap.get(unicode(userEmailEventNameData))
        return UserEmailEventListenerFactory.getInstance(abeClientInformation, userEmailEventConfigurationInterface, userInterface)
# from java.util.HashMap import HashMap
# from org.allbinary.business.user.UserInterface import UserInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface
# from org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


