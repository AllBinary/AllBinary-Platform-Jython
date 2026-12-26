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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import datetime
from ab.java.util.Calendar import Calendar
from ab.admin.taghelpers.TagHelper import TagHelper


@java_inherited_overloads
class AuthenticationHelper(TagHelper):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("weblisketSession", None)
        vars(self).setdefault("authenticated", None)
        vars(self).setdefault("sessionUserName", None)
        vars(self).setdefault("role", None)
        vars(self).setdefault("timeout", None)
        vars(self).setdefault("attemptsInteger", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "weblisketSession" not in vars(self): self.weblisketSession = None
        if "authenticated" not in vars(self): self.authenticated = None
        if "sessionUserName" not in vars(self): self.sessionUserName = None
        if "role" not in vars(self): self.role = None
        if "timeout" not in vars(self): self.timeout = None
        if "attemptsInteger" not in vars(self): self.attemptsInteger = None

    def __init__(self, *args):
        if len(args) == 2:
            AuthenticationHelper.__jconstructor2(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or any(base.__name__ == "HashMap" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "PageContext" for base in type(args[1]).__mro__)):
            AuthenticationHelper._constructor2_1(self, *args)
        else:
            AuthenticationHelper._constructor2_2(self, *args)
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def _constructor2_1(self, hashMap, pageContext):
        AuthenticationHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        AuthenticationHelper.__jconstructor2(self, hashMap, pageContext.getRequest())
    

    @java_hints(hashMap="HashMap", httpServletRequest="HttpServletRequest")
    def _constructor2_2(self, hashMap, httpServletRequest):
        AuthenticationHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(AuthenticationHelper, self).__init__()
        AuthenticationHelper._init_fields(self)
        self.weblisketSession = WeblisketSession(hashMap, httpServletRequest)
        self.getFormData()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATION):
            self.logUtil.putF(self.outputSessionInfo(), self, self.commonStrings.CONSTRUCTOR)
    

    # throws Exception
    def getFormData(self):
        self.authenticated = self.weblisketSession.getAuthentication()
        self.sessionUserName = self.weblisketSession.getUserName()
        self.role = self.weblisketSession.getRole()
        self.attemptsInteger = self.weblisketSession.getAttempts()
        self.timeout = self.weblisketSession.getTimeout()
    

    # throws Exception
    def invalidateSession(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.weblisketSession.clear()
            return int(TagSupport.EVAL_BODY_INCLUDE)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATIONERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "invalidateSession()", e)
            return None
    

    def isSessionOld(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if self.role is not None:
            timeCreated = self.weblisketSession.getCreationTime()
            sessionTimout = self.role.getSessionTimeout()
            calendar = Calendar.getInstance()
            timeFirst = calendar.getTimeInMillis() - sessionTimout
            if timeFirst > timeCreated:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATION):
                    stringBuffer = StringMaker()
                    stringBuffer.append("Session Is Old - Timeout: ")
                    stringBuffer.appendlong(sessionTimout)
                    stringBuffer.append(" Eval: ")
                    stringBuffer.appendlong(timeFirst)
                    stringBuffer.append(" > ")
                    stringBuffer.appendlong(timeCreated)
                    self.logUtil.putF(unicode(stringBuffer), self, "isSessionOld()")
                return True
        else:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATION):
                self.logUtil.putF("Role Is Not In Session", self, "isSessionOld()")
        return java_predicate(self, "isRarelyUsedSession")
    

    def isRarelyUsedSession(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if self.role is not None:
            timeCreated = self.weblisketSession.getCreationTime()
            lastAccess = self.weblisketSession.getLastAccessedTime()
            inactivityAllowed = self.role.getSessionInactivityTimeout()
            calendar = Calendar.getInstance()
            timeFirst = calendar.getTimeInMillis() - lastAccess
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATION):
                stringBuffer = StringMaker()
                stringBuffer.append("Session Is Rarely Used - Timeout: ")
                stringBuffer.appendlong(lastAccess)
                stringBuffer.append(" Eval: ")
                stringBuffer.appendlong(timeFirst)
                stringBuffer.append(" > ")
                stringBuffer.appendlong(inactivityAllowed)
                self.logUtil.putF(unicode(stringBuffer), self, "isRarelyUsedSession()")
        else:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATION):
                self.logUtil.putF("Role Is Not In Session", self, "isRarelyUsedSession()")
        return False
    

    def validRole(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            stringBuffer.append("Trying New login<p/>")
            return unicode(stringBuffer)
        except Exception as e:
            error = "Failed to set valid role"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATIONERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "validRole()", e)
            return error
    

    def invalidRole(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.weblisketSession.setAuthenticated(False)
            stringBuffer = StringMaker()
            stringBuffer.append("Sorry your username and password is invalid on this page. ")
            stringBuffer.append("Trying New login<p/>")
            return unicode(stringBuffer)
        except Exception as e:
            error = "Failed to set role invalid"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATIONERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "invalidRole()", e)
            return error
    

    # throws Exception
    def isAuthenticated(self):
        from ab.org.allbinary.logic.java.bool.BooleanUtil import BooleanUtil
        if BooleanUtil.getInstance().getFromString(self.authenticated):
            return True
        else:
            return False
    

    @java_hints(roles="BasicArrayList")
    def isAuthenticationSessionValid(self, roles):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        from ab.org.allbinary.business.user.role.BasicUserRole import BasicUserRole
        from ab.org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
        from ab.org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
        from ab.org.allbinary.data.tables.user.UserEntityInterface import UserEntityInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if self.role is not None:
                if java_predicate(self, "isAuthenticated"):
                    if self.sessionUserName is not None:
                        basicUserRole = self.role.getBasicUserRole()
                        basicUserRoleArray = roles.toArray()
                        size = len(basicUserRoleArray)
                        for index in range(0, size):
                            mustBeOfRole = basicUserRoleArray[index]
                            if java_equals(basicUserRole, mustBeOfRole):
                                if java_equals(basicUserRole, UserRoleFactory.getInstance().CUSTOMER):
                                    userEntityInterface = UserEntityFactory.getInstance()
                                    userInterface = userEntityInterface.getUser(self.sessionUserName)
                                    if not (java_predicate(userInterface, "isSessionValid")):
                                        return False
                                return True
                    return False
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATION):
                    self.logUtil.putF("Role Is Not In Session", self, "isAuthenticationSessionValid()")
            return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATIONERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "isAuthenticatedSessionValid()", e)
            return False
    

    def nextAttempt(self):
        if self.attemptsInteger is not None and int(self.attemptsInteger) > 0:
            self.weblisketSession.setAttempts(int((_jw if [_jw for _jw in (int(self.attemptsInteger) + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        else:
            self.weblisketSession.setAttempts(int(1))
    

    @java_hints(userName="str", password="str")
    def processIfNewLogin(self, userName, password):
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        from ab.org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
        from ab.org.allbinary.data.tables.user.UserEntityInterface import UserEntityInterface
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATIONERROR):
                self.logUtil.putF("Starting: " + (userName if userName is not None else "null"), self, "processIfNewLogin()")
            if userName is not None and java_compare_to(userName, StringUtil.getInstance().EMPTY_STRING) != 0 and password is not None and java_compare_to(password, StringUtil.getInstance().EMPTY_STRING) != 0:
                login = None
                userEntityInterface = UserEntityFactory.getInstance()
                login = userEntityInterface.login(userName, password)
                if java_compare_to(login, GLOBALS2.LOGINSUCCESS) == 0:
                    userInterface = userEntityInterface.getUser(userName)
                    if java_predicate(userInterface, "isSessionValid"):
                        self.weblisketSession.setAttempts(int(0))
                        return True
                self.nextAttempt()
                return False
            self.nextAttempt()
            return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATIONERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "processIfNewLogin()", e)
            return False
    

    def processInvalidation(self):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.java.bool.BooleanUtil import BooleanUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if BooleanUtil.getInstance().getFromString(self.timeout):
                self.invalidateSession()
                return True
            if True:
                self.weblisketSession.setTimeout(BooleanFactory.getInstance().TRUE_STRING)
                return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATIONERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "processInvalidation()", e)
            return False
    

    def outputSessionInfo(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            calendar = Calendar.getInstance()
            timeCreated = self.weblisketSession.getCreationTime()
            stringBuffer = StringMaker()
            lastAccess = self.weblisketSession.getLastAccessedTime()
            stringBuffer.append("Time Since Last Access: " + java_str((calendar.getTimeInMillis() - lastAccess)) + "<br/>\n")
            if self.role is not None:
                stringBuffer.append("Auth: ")
                stringBuffer.append(self.authenticated)
                stringBuffer.append(" UserName: ")
                stringBuffer.append(self.sessionUserName)
                stringBuffer.append(" Role: ")
                stringBuffer.append(unicode(self.role))
                stringBuffer.append("<br/>\n")
                stringBuffer.append("Time Left: ")
                stringBuffer.appendlong(int((self.role.getSessionTimeout() - (calendar.getTimeInMillis() - timeCreated))))
                stringBuffer.append("<br/>\n")
                stringBuffer.append("Inactivity Time Allowed: ")
                stringBuffer.appendlong(int(self.role.getSessionTimeout()))
                stringBuffer.append("<br/>\n")
                stringBuffer.append("Inactivity Time Allowed: ")
                stringBuffer.appendlong(int(self.role.getSessionInactivityTimeout()))
                stringBuffer.append("<br/>\n")
            else:
                stringBuffer.append("Role Is Not Set<br/>\n")
            return unicode(stringBuffer)
        except Exception as e:
            return "Error"
    

    def getRole(self):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        return self.role
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from javax.servlet.jsp.tagext.TagSupport import TagSupport
# from org.allbinary.business.user.UserInterface import UserInterface
# from org.allbinary.business.user.role.BasicUserRole import BasicUserRole
# from org.allbinary.business.user.role.UserRole import UserRole
# from org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
# from org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
# from org.allbinary.data.tables.user.UserEntityInterface import UserEntityInterface
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.java.bool.BooleanUtil import BooleanUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


