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

from ab.org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventConfigurationInterface import UserEmailEventConfigurationInterface


class UserEmailEventConfiguration(UserEmailEventConfigurationInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "name" not in vars(self): self.name = None
        if "eventListenerClassPath" not in vars(self): self.eventListenerClassPath = None

    def __init__(self, *args):
        if len(args) == 0:
            UserEmailEventConfiguration._constructor0(self, *args)
        elif len(args) == 1:
            UserEmailEventConfiguration._constructor1(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        UserEmailEventConfiguration._init_fields(self)
        self.setName(StringUtil.getInstance().EMPTY_STRING)
        self.setEventListenerClassPath(StringUtil.getInstance().EMPTY_STRING)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            self.logUtil.putF("New", self, " Constructor")
    

    def _constructor1(self, hashMap):
        from ab.org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventConfigurationData import UserEmailEventConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventConfigurationData import UserEmailEventConfigurationData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        UserEmailEventConfiguration._init_fields(self)
        self.setName(hashMap.get(UserEmailEventConfigurationData.NAME))
        self.setEventListenerClassPath(hashMap.get(UserEmailEventConfigurationData.LISTENER_CLASSPATH))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            self.logUtil.putF("Log: " + unicode(self.log()), self, " Constructor")
    

    def getName(self):
        return self.name
    

    def setName(self, name):
        self.name = name
    

    def getEventListenerClassPath(self):
        return self.eventListenerClassPath
    

    def setEventListenerClassPath(self, eventListenerClassPath):
        self.eventListenerClassPath = eventListenerClassPath
    

    def log(self):
        return "\nUser Email Event Log Info:" + "\nName: " + self.getName() + "\nEventListenerClassPath: " + unicode(self.getEventListenerClassPath())
# from java.util.HashMap import HashMap
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


