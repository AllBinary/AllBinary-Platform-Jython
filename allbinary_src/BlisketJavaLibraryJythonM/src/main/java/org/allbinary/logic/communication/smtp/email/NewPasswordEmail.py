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
# package org.allbinary.logic.communication.smtp.email

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class NewPasswordEmail(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
        if "userInterface" not in vars(self): self.userInterface = None
        if "newPassword" not in vars(self): self.newPassword = None
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", userInterface="UserInterface", newPassword="str")
    def __init__(self, abeClientInformation, userInterface, newPassword):
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        NewPasswordEmail._init_fields(self)
        self.abeClientInformation = abeClientInformation
        self.userInterface = userInterface
        self.newPassword = newPassword
    

    # throws Exception
    def process(self):
        self.notifyStoreAdmin()
        self.notifyUser()
    

    # throws Exception
    def notifyStoreAdmin(self):
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
        from ab.org.allbinary.logic.communication.smtp.event.handler.UserEmailEventHandler import UserEmailEventHandler
        from ab.org.allbinary.logic.communication.smtp.event.handler.factory.AdminUserEmailEventHandlerSingletons import AdminUserEmailEventHandlerSingletons
        from ab.org.allbinary.logic.communication.smtp.info.AdminEmailInfo import AdminEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
                self.logUtil.putF("notifyStoreAdmin", self, "notifyStoreAdmin")
            emailSubject = "New Password For User: " + (_js if [_js for _js in (self.userInterface.getUserName(),)][0] is not None else "null")
            emailBody = "New Password: " + (self.newPassword if self.newPassword is not None else "null")
            basicEmailInfo = AdminEmailInfo(emailSubject, emailBody)
            emailInfo = EmailInfo(basicEmailInfo)
            adminUserEmailEventHandler = AdminUserEmailEventHandlerSingletons.getInstance().getInstance(self.abeClientInformation, UserEmailEventNameData.NEWPASSWORD)
            adminUserEmailEventHandler.receiveEmailInfo(UserEmailEventNameData.NEWPASSWORD, emailInfo)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGINGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "emailAdmin", e)
    

    # throws Exception
    def notifyUser(self):
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
        from ab.org.allbinary.logic.communication.smtp.event.handler.UserEmailEventHandler import UserEmailEventHandler
        from ab.org.allbinary.logic.communication.smtp.event.handler.factory.UserEmailEventHandlerSingletons import UserEmailEventHandlerSingletons
        from ab.org.allbinary.logic.communication.smtp.info.AdminEmailInfo import AdminEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
                self.logUtil.putF("Email User", self, "notifyUser()")
            subject = "New Password"
            body = "New Password: " + (self.newPassword if self.newPassword is not None else "null")
            basicEmailInfo = AdminEmailInfo(subject, body)
            emailInfo = EmailInfo(basicEmailInfo)
            userEmailEventHandler = UserEmailEventHandlerSingletons.getInstance().getInstance(self.abeClientInformation, UserEmailEventNameData.NEWPASSWORD, self.userInterface)
            userEmailEventHandler.receiveEmailInfo(UserEmailEventNameData.NEWPASSWORD, emailInfo)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGINGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "notifyUser", e)
            raise e
# from org.allbinary.business.user.UserInterface import UserInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
# from org.allbinary.logic.communication.smtp.event.handler.UserEmailEventHandler import UserEmailEventHandler
# from org.allbinary.logic.communication.smtp.event.handler.factory.AdminUserEmailEventHandlerSingletons import AdminUserEmailEventHandlerSingletons
# from org.allbinary.logic.communication.smtp.event.handler.factory.UserEmailEventHandlerSingletons import UserEmailEventHandlerSingletons
# from org.allbinary.logic.communication.smtp.info.AdminEmailInfo import AdminEmailInfo
# from org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
# from org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


