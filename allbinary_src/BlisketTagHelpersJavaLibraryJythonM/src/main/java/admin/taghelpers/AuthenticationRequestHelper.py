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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.admin.taghelpers.TagHelper import TagHelper


@java_inherited_overloads
class AuthenticationRequestHelper(TagHelper):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("abeClientInformation", None)
        vars(self).setdefault("weblisketSession", None)
        vars(self).setdefault("request", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
        self.logUtil = LogUtil.getInstance()
        self.abeClientInformation = ServiceClientInformationInterfaceFactory.getInstance()
        if "weblisketSession" not in vars(self): self.weblisketSession = None
        if "request" not in vars(self): self.request = None

    def __init__(self, *args):
        if len(args) == 2:
            AuthenticationRequestHelper.__jconstructor2(self, *args)

    def __jconstructor2(self, *args):
        if True and not isinstance(args[0], (basestring, list, int, long, float)) and (args[1] is None or any(base.__name__ == "PageContext" for base in type(args[1]).__mro__)):
            AuthenticationRequestHelper._constructor2_1(self, *args)
        else:
            AuthenticationRequestHelper._constructor2_2(self, *args)
    

    def _constructor2_1(self, hashMap, pageContext):
        AuthenticationRequestHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        super(AuthenticationRequestHelper, self).__init__()
        AuthenticationRequestHelper._init_fields(self)
        self.weblisketSession = WeblisketSession(hashMap, pageContext)
        self.request = pageContext.getRequest()
    

    def _constructor2_2(self, hashMap, httpServletRequest):
        AuthenticationRequestHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        super(AuthenticationRequestHelper, self).__init__()
        AuthenticationRequestHelper._init_fields(self)
        self.weblisketSession = WeblisketSession(hashMap, httpServletRequest)
        self.request = httpServletRequest
    

    # throws Exception
    def generateNewPassword(self):
        if self.weblisketSession is not None and self.weblisketSession.getId() is not None:
            startIndex = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_length"]).java_length(self.weblisketSession.getId())
            if startIndex >= 8:
                return self.weblisketSession.getId().substring(startIndex - 8)
            else:
                raise Exception("Error Generating New Password")
        else:
            raise Exception("No Session Available For Generating New Password")
    

    def newPassword(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        from ab.org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
        from ab.org.allbinary.data.tables.user.UserEntityInterface import UserEntityInterface
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.communication.smtp.email.NewPasswordEmail import NewPasswordEmail
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            userName = self.request.getParameter(WeblisketSessionData.REMOVABLEUSERNAME)
            email = self.request.getParameter(UserData.MAINEMAIL)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                self.logUtil.putF("Generating New Password For: " + userName, self, "newPassword()")
            userEntityInterface = UserEntityFactory.getInstance()
            userInterface = userEntityInterface.getUser(userName)
            if userInterface.getMainEmail().compareTo(email) != 0:
                if userInterface.getSecondaryEmail() is not None and userInterface.getSecondaryEmail().compareTo(email) != 0:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                        self.logUtil.putF("Requested Email Is Not In User Profile", self, "newPassword()")
                    return False
            newPassword = self.generateNewPassword()
            userInterface.setPassword(newPassword)
            newPasswordHashMap = userInterface.toPasswordHashMap()
            UserEntityFactory.getInstance().update(userName, newPasswordHashMap)
            NewPasswordEmail(self.abeClientInformation, userInterface, newPassword).process()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                self.logUtil.putF("Generated New Password For: " + userName, self, "newPassword()")
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "newPassword()", e)
            return False
    

    def changePassword(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        from ab.org.allbinary.business.user.password.Password import Password
        from ab.org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
        from ab.org.allbinary.data.tables.user.UserEntityInterface import UserEntityInterface
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.communication.smtp.email.NewPasswordEmail import NewPasswordEmail
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            userName = self.request.getParameter(WeblisketSessionData.REMOVABLEUSERNAME)
            passwordString = self.request.getParameter(WeblisketSessionData.REMOVABLEPASSWORD)
            newPassword = self.request.getParameter(WeblisketSessionData.REMOVABLENEWPASSWORD)
            newReenteredPassword = self.request.getParameter(WeblisketSessionData.REMOVABLEREENTERNEWPASSWORD)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                self.logUtil.putF("Changing Password For User: " + userName, self, "changePassword()")
            password = Password(newPassword)
            if not (java_predicate(password, "isValid")):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                    self.logUtil.putF("New Password Is Not Valid", self, "changePassword()")
                return False
            if ((newPassword > newReenteredPassword) - (newPassword < newReenteredPassword)) != 0:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                    self.logUtil.putF("New Password Fields Do Not Match", self, "changePassword()")
                return False
            sessionPassword = self.weblisketSession.getPassword()
            userEntityInterface = UserEntityFactory.getInstance()
            userInterface = userEntityInterface.getUser(userName)
            login = userEntityInterface.login(userName, passwordString)
            if ((login > GLOBALS2.LOGINSUCCESS) - (login < GLOBALS2.LOGINSUCCESS)) == 0:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                    self.logUtil.putF("Authentication Successful", self, "changePassword()")
                newPasswordHashMap = password.toHashMap(None)
                UserEntityFactory.getInstance().update(userName, newPasswordHashMap)
                NewPasswordEmail(self.abeClientInformation, userInterface, newPassword).process()
                return True
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                self.logUtil.putF("Authentication Failed", self, "changePassword()")
            return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERERROR):
                self.logUtil.put("Authentication Failed", self, "changePassword()", e)
            return False
    

    def isRoleValid(self, userName, password, roles):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        from ab.org.allbinary.business.user.role.BasicUserRole import BasicUserRole
        from ab.org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
        from ab.org.allbinary.data.tables.user.UserEntityInterface import UserEntityInterface
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            userEntityInterface = UserEntityFactory.getInstance()
            userInterface = userEntityInterface.getUser(userName)
            if userInterface.getRole() is None:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                    self.logUtil.putF("Role is null: " + unicode(userInterface.getRole()) + " Valid Roles: " + unicode(roles), self, "isRoleValid()")
                return False
            basicUserRoleArray = roles.toArray()
            size = len(basicUserRoleArray)
            for index in range(0, size):
                nextRole = basicUserRoleArray[index]
                if java_equals(userInterface.getRole().getBasicUserRole(), nextRole):
                    userInterface.validateSession(self.weblisketSession)
                    self.request.removeAttribute(WeblisketSessionData.REMOVABLEUSERNAME)
                    self.request.removeAttribute(WeblisketSessionData.REMOVABLEPASSWORD)
                    return True
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                stringBuffer = StringMaker()
                stringBuffer.append("Role is not valid: ")
                stringBuffer.append(unicode(userInterface.getRole()))
                stringBuffer.append(" Valid Roles: ")
                stringBuffer.append(unicode(roles))
                self.logUtil.putF(unicode(stringBuffer), self, "isRoleValid()")
            return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "isRoleValid()", e)
            return False
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.UserInterface import UserInterface
# from org.allbinary.business.user.password.Password import Password
# from org.allbinary.business.user.role.BasicUserRole import BasicUserRole
# from org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
# from org.allbinary.data.tables.user.UserEntityInterface import UserEntityInterface
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.smtp.email.NewPasswordEmail import NewPasswordEmail
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


