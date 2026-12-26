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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationInterface import EmailServerConfigurationInterface


class EmailServerConfiguration(EmailServerConfigurationInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "accountName" not in vars(self): self.accountName = None
        if "password" not in vars(self): self.password = None
        if "smtpServer" not in vars(self): self.smtpServer = None

    def __init__(self, *args):
        if len(args) == 0:
            EmailServerConfiguration._constructor0(self, *args)
        elif len(args) == 1:
            EmailServerConfiguration._constructor1(self, *args)
        elif len(args) == 3:
            EmailServerConfiguration._constructor3(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        EmailServerConfiguration._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(commonStrings.START, self, commonStrings.CONSTRUCTOR)
        self.setSmtpServer(StringUtil.getInstance().EMPTY_STRING)
    

    @java_hints(hashMap="HashMap")
    def _constructor1(self, hashMap):
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        EmailServerConfiguration._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(commonStrings.START, self, "EmailServerConfiguration(HashMap)")
        self.setAccountName(hashMap.get(EmailServerConfigurationData.ACCOUNT))
        self.setPassword(hashMap.get(EmailServerConfigurationData.PASSWORD))
        self.setSmtpServer(hashMap.get(EmailServerConfigurationData.SERVER))
        self.log()
    

    @java_hints(account="str", password="str", server="str")
    def _constructor3(self, account, password, server):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        EmailServerConfiguration._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(commonStrings.START, self, "EmailServerConfiguration(HashMap)")
        self.setAccountName(account)
        self.setPassword(password)
        self.setSmtpServer(server)
        self.log()
    

    @java_hints(value="str")
    def setSmtpServer(self, value):
        self.smtpServer = value
    

    def getSmtpServer(self):
        return self.smtpServer
    

    def getAccountName(self):
        return self.accountName
    

    @java_hints(accountName="str")
    def setAccountName(self, accountName):
        self.accountName = accountName
    

    def getPassword(self):
        return self.password
    

    @java_hints(password="str")
    def setPassword(self, password):
        self.password = password
    

    def log(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            self.logUtil.putF(unicode(self), self, "EmailServerConfiguration")
    

    def toString(self):
        return "Email Server Configuration:\n" + "Smtp Server: \n" + (_js if [_js for _js in (self.getSmtpServer(),)][0] is not None else "null") + "\nAccount Name: " + (_js if [_js for _js in (self.getAccountName(),)][0] is not None else "null") + "\nPassword: " + (_js if [_js for _js in (self.getPassword(),)][0] is not None else "null")

    def __str__(self):
        return self.toString()
# from java.util.HashMap import HashMap
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


