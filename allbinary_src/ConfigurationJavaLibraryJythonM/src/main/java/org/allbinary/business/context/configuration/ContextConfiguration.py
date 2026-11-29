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

from ab.org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface


class ContextConfiguration(ContextConfigurationInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "emailServerConfigurationInterface" not in vars(self): self.emailServerConfigurationInterface = None

    def __init__(self, *args):
        if len(args) == 0:
            ContextConfiguration._constructor0(self, *args)
        elif len(args) == 1:
            ContextConfiguration._constructor1(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfiguration import EmailServerConfiguration
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationInterface import EmailServerConfigurationInterface
        ContextConfiguration._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, "ContextConfiguration")
        self.setEmailServerConfigurationInterface(EmailServerConfiguration())
    

    def _constructor1(self, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfiguration import EmailServerConfiguration
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationInterface import EmailServerConfigurationInterface
        ContextConfiguration._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, "ContextConfiguration(HashMap)")
        self.setEmailServerConfigurationInterface(EmailServerConfiguration(hashMap))
    

    def getEmailServerConfigurationInterface(self):
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationInterface import EmailServerConfigurationInterface
        return self.emailServerConfigurationInterface
    

    def setEmailServerConfigurationInterface(self, emailServerConfigurationInterface):
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationInterface import EmailServerConfigurationInterface
        self.emailServerConfigurationInterface = emailServerConfigurationInterface
# from java.util.HashMap import HashMap
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfiguration import EmailServerConfiguration
# from org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationInterface import EmailServerConfigurationInterface
# from org.allbinary.string.CommonStrings import CommonStrings


