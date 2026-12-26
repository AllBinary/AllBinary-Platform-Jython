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
# package admin.tags

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import datetime
from ab.java.util.Calendar import Calendar
from ab.tags.CustomTagSupport import CustomTagSupport


@java_inherited_overloads
class FileAuthenticationTag(CustomTagSupport):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("attemptsInteger", None)
        vars(self).setdefault("weblisketSession", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("command", None)
        vars(self).setdefault("userName", None)
        vars(self).setdefault("password", None)
        vars(self).setdefault("newPassword", None)
        vars(self).setdefault("authenticated", None)
        vars(self).setdefault("sessionUserName", None)
        vars(self).setdefault("role", None)
        vars(self).setdefault("timeout", None)
        vars(self).setdefault("roles", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "attemptsInteger" not in vars(self): self.attemptsInteger = None
        if "weblisketSession" not in vars(self): self.weblisketSession = None
        if "request" not in vars(self): self.request = None
        if "command" not in vars(self): self.command = None
        if "userName" not in vars(self): self.userName = None
        if "password" not in vars(self): self.password = None
        if "newPassword" not in vars(self): self.newPassword = None
        if "authenticated" not in vars(self): self.authenticated = None
        if "sessionUserName" not in vars(self): self.sessionUserName = None
        if "role" not in vars(self): self.role = None
        if "timeout" not in vars(self): self.timeout = None
        if "roles" not in vars(self): self.roles = None
    

    def __init__(self):
        FileAuthenticationTag._java_defaults(self)
        super(FileAuthenticationTag, self).__init__()
        FileAuthenticationTag._init_fields(self)
    

    @java_hints(command="str")
    def setCommand(self, command):
        self.command = command
    

    @java_hints(userName="str")
    def setUserName(self, userName):
        self.userName = userName
    

    @java_hints(value="str")
    def setPassword(self, value):
        self.password = value
    

    @java_hints(value="str")
    def setNewPassword(self, value):
        self.newPassword = value
    

    @java_hints(values="BasicArrayList")
    def setRoles(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.roles = values
    

    @java_hints(storedRole="BasicUserRole", userName="str")
    def makeSessionValid(self, storedRole, userName):
        from ab.org.allbinary.business.user.role.BasicUserRole import BasicUserRole
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        self.weblisketSession.setAuthenticated()
        self.weblisketSession.setRole(storedRole)
        self.weblisketSession.setUserName(userName)
        self.request.removeAttribute(WeblisketSessionData.REMOVABLEUSERNAME)
        self.request.removeAttribute(WeblisketSessionData.REMOVABLEPASSWORD)
    

    def getFormData(self):
        self.authenticated = self.weblisketSession.getAuthentication()
        self.sessionUserName = self.weblisketSession.getUserName()
        self.role = self.weblisketSession.getRole()
        self.attemptsInteger = self.weblisketSession.getAttempts()
        self.timeout = self.weblisketSession.getTimeout()
    

    def nextAttempt(self):
        if self.attemptsInteger is not None and int(self.attemptsInteger) > 0:
            self.weblisketSession.setAttempts(int((_jw if [_jw for _jw in (int(self.attemptsInteger) + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        else:
            self.weblisketSession.setAttempts(int(1))
    

    # throws LicensingException
    def changePassword(self):
        from ab.org.allbinary.business.init.InstallerInfo import InstallerInfo
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            userName = self.request.getParameter(WeblisketSessionData.REMOVABLEUSERNAME)
            password = self.request.getParameter(WeblisketSessionData.REMOVABLEPASSWORD)
            newPassword = self.request.getParameter(WeblisketSessionData.REMOVABLENEWPASSWORD)
            newReenteredPassword = self.request.getParameter(WeblisketSessionData.REMOVABLEREENTERNEWPASSWORD)
            if java_compare_to(newPassword, newReenteredPassword) != 0:
                return False
            installerInfo = InstallerInfo()
            if installerInfo.isValid(userName, password):
                installerInfo.setPassword(newPassword)
                installerInfo.write()
                self.weblisketSession.setUserName(userName)
                self.weblisketSession.setPassword(newPassword)
                return True
            return False
        except LicensingException as e:
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "invalidateSession()", e)
            return False
    

    def invalidateSession(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.weblisketSession.clear()
            return int(int(TagSupport.EVAL_BODY_INCLUDE))
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "invalidateSession()", e)
            return TagSupport.SKIP_BODY
    

    # throws LicensingException
    def isSessionOld(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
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
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "isSessionOld()", e)
            return False
    

    def isRarelyUsedSession(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if self.role is not None:
            timeCreated = self.weblisketSession.getCreationTime()
            lastAccess = self.weblisketSession.getLastAccessedTime()
            timePassed = self.role.getSessionInactivityTimeout()
            calendar = Calendar.getInstance()
            timeFirst = calendar.getTimeInMillis() - lastAccess
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATION):
                stringBuffer = StringMaker()
                stringBuffer.append("Session Is Rarely Used - Timeout: ")
                stringBuffer.appendlong(lastAccess)
                stringBuffer.append(" Eval: ")
                stringBuffer.appendlong(timeFirst)
                stringBuffer.append(" > ")
                stringBuffer.appendlong(timePassed)
                self.logUtil.putF(unicode(stringBuffer), self, "isRarelyUsedSession()")
        else:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().AUTHENTICATION):
                self.logUtil.putF("Role Is Not In Session", self, "isRarelyUsedSession()")
        return False
    

    # throws LicensingException
    def isRoleValid(self):
        from ab.org.allbinary.business.user.role.BasicUserRoleFactory import BasicUserRoleFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.makeSessionValid(BasicUserRoleFactory.getInstance().INSTALLER, self.userName)
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "isRoleValid()", e)
            return False
    

    # throws LicensingException
    def validRole(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            stringBuffer.append("Trying New login<p>")
            return unicode(stringBuffer)
        except Exception as e:
            error = "Failed to set valid role"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "validRole()", e)
            return error
    

    # throws LicensingException
    def invalidRole(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.weblisketSession.setAuthenticated(False)
            stringBuffer = StringMaker()
            stringBuffer.append("Sorry your username and password is invalid on this page.")
            stringBuffer.append("Trying New login<p>")
            return unicode(stringBuffer)
        except Exception as e:
            error = "Failed to set role invalid"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "invalidRole()", e)
            return error
    

    # throws LicensingException
    def isAuthenticationSessionValid(self):
        from ab.org.allbinary.business.user.role.BasicUserRole import BasicUserRole
        from ab.org.allbinary.logic.java.bool.BooleanUtil import BooleanUtil
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if BooleanUtil.getInstance().getFromString(self.authenticated):
                size = self.roles.size()
                for index in range(0, size):
                    mustBeOfRole = self.roles.get(index)
                    if self.sessionUserName is not None and java_equals(self.role, mustBeOfRole):
                        return True
                return False
            return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "isAuthenticationSessionValid()", e)
            return False
    

    # throws LicensingException
    def processIfNewLogin(self):
        from ab.org.allbinary.business.init.InstallerInfo import InstallerInfo
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERERROR):
                self.logUtil.putF("Starting for User: " + (self.userName if self.userName is not None else "null") + " Attempt: " + java_str(self.weblisketSession.getAttempts()), self, "processIfNewLogin()")
            if self.userName is not None and java_compare_to(self.userName, StringUtil.getInstance().EMPTY_STRING) != 0 and self.password is not None and java_compare_to(self.password, StringUtil.getInstance().EMPTY_STRING) != 0:
                login = None
                installerInfo = InstallerInfo()
                if installerInfo.isValid(self.userName, self.password):
                    login = GLOBALS2.LOGINSUCCESS
                else:
                    login = GLOBALS2.LOGINFAILED
                if java_compare_to(login, GLOBALS2.LOGINSUCCESS) == 0:
                    self.weblisketSession.setAttempts(int(0))
                    return True
                self.nextAttempt()
                return False
            self.nextAttempt()
            return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "processIfNewLogin()", e)
            return False
    

    # throws LicensingException
    def processInvalidation(self):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.java.bool.BooleanUtil import BooleanUtil
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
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
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "isSetToInvalidate()", e)
            return False
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.communication.http.request.session.BasicWeblisketSession import BasicWeblisketSession
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringUtil = StringUtil.getInstance()
            self.request = self.pageContext.getRequest()
            self.weblisketSession = BasicWeblisketSession(self.pageContext)
            self.getFormData()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                self.logUtil.putF("Started", self, self.tagStrings.DO_START_TAG)
            if self.command is not None:
                if java_compare_to(self.command, GLOBALS2.CHANGEPASSWORD) == 0:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                        self.logUtil.putF("Change Password", self, self.tagStrings.DO_START_TAG)
                    if not (self.changePassword()):
                        self.pageContext.getOut().print_("Password Change Attempt Failed.<p>")
                        return self.EVAL_BODY_INCLUDE
                    else:
                        self.pageContext.getOut().print_("Password Changed Successfully.<p>")
                        return self.SKIP_BODY
                elif java_compare_to(self.command, WeblisketSessionData.INVALIDATESESSION) == 0:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                        self.logUtil.putF("INVALIDATESESSION", self, self.tagStrings.DO_START_TAG)
                    return self.invalidateSession()
                else:
                    if java_predicate(self, "isSessionOld"):
                        if self.processInvalidation():
                            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                                self.logUtil.putF("Processing Invalidation", self, self.tagStrings.DO_START_TAG)
                            self.pageContext.getOut().print_("Please login again.<p>")
                            if java_compare_to(self.command, GLOBALS2.PROCESSBODYIFAUTHENTICATED) == 0:
                                return TagSupport.SKIP_BODY
                            else:
                                return TagSupport.EVAL_BODY_INCLUDE
                        else:
                            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                                self.logUtil.putF("Preparing session for invalidation", self, self.tagStrings.DO_START_TAG)
                            if java_compare_to(self.command, GLOBALS2.PROCESSBODYIFAUTHENTICATED) == 0:
                                return TagSupport.SKIP_BODY
                            else:
                                return TagSupport.EVAL_BODY_INCLUDE
                    if (self.userName is None or java_compare_to(self.userName, stringUtil.EMPTY_STRING) == 0) and (self.password is None or java_compare_to(self.password, stringUtil.EMPTY_STRING) == 0) and self.roles is not None and java_predicate(self, "isAuthenticationSessionValid"):
                        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                            self.logUtil.putF("Authenticated session is valid", self, self.tagStrings.DO_START_TAG)
                        if java_compare_to(self.command, GLOBALS2.PROCESSBODYIFAUTHENTICATED) == 0:
                            return TagSupport.EVAL_BODY_INCLUDE
                        else:
                            return TagSupport.SKIP_BODY
                    if self.userName is not None and self.password is not None and self.processIfNewLogin():
                        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                            self.logUtil.putF("Processing new login.", self, self.tagStrings.DO_START_TAG)
                        if java_predicate(self, "isRoleValid"):
                            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                                self.logUtil.putF("Role is valid - Processing new login", self, self.tagStrings.DO_START_TAG)
                            self.pageContext.getOut().print_(self.validRole())
                            if java_compare_to(self.command, GLOBALS2.PROCESSBODYIFAUTHENTICATED) == 0:
                                return self.EVAL_BODY_INCLUDE
                            else:
                                return self.SKIP_BODY
                        else:
                            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                                self.logUtil.putF("Role is not valid - Processing new login", self, self.tagStrings.DO_START_TAG)
                            self.pageContext.getOut().print_(self.invalidRole())
                            if java_compare_to(self.command, GLOBALS2.PROCESSBODYIFAUTHENTICATED) == 0:
                                return self.SKIP_BODY
                            else:
                                return self.EVAL_BODY_INCLUDE
                    else:
                        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                            self.logUtil.putF("Invalid Login", self, self.tagStrings.DO_START_TAG)
                        if self.userName is not None and java_compare_to(self.userName, StringUtil.getInstance().EMPTY_STRING) != 0 and self.password is not None and java_compare_to(self.password, StringUtil.getInstance().EMPTY_STRING) != 0:
                            self.pageContext.getOut().print_("Sorry your username and/or password is invalid.<p>")
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                        stringBuffer = StringMaker()
                        stringBuffer.append("Major authentication error - userName: ")
                        stringBuffer.append(self.userName)
                        stringBuffer.append(" Password: ")
                        stringBuffer.append(self.password)
                        stringBuffer.append(" Command: ")
                        stringBuffer.append(self.command)
                        self.logUtil.putF(unicode(stringBuffer), self, self.tagStrings.DO_START_TAG)
                    if java_compare_to(self.command, GLOBALS2.PROCESSBODYIFAUTHENTICATED) == 0:
                        return TagSupport.SKIP_BODY
                    else:
                        return TagSupport.EVAL_BODY_INCLUDE
            return self.SKIP_BODY
        except LicensingException as e:
            AbResponseHandler.sendJspTagLicensingRedirect(self.pageContext, e)
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from java.util.Calendar import Calendar
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.JspTagException import JspTagException
# from javax.servlet.jsp.tagext.TagSupport import TagSupport
# from org.allbinary.business.init.InstallerInfo import InstallerInfo
# from org.allbinary.business.user.role.BasicUserRole import BasicUserRole
# from org.allbinary.business.user.role.BasicUserRoleFactory import BasicUserRoleFactory
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.http.request.session.BasicWeblisketSession import BasicWeblisketSession
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.java.bool.BooleanUtil import BooleanUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


