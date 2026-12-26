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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.tags.CustomTagSupport import CustomTagSupport


@java_inherited_overloads
class AuthenticationTag(CustomTagSupport):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("command", None)
        vars(self).setdefault("userName", None)
        vars(self).setdefault("password", None)
        vars(self).setdefault("newPassword_field", None)
        vars(self).setdefault("roles", None)
        vars(self).setdefault("propertiesHashMap", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "command" not in vars(self): self.command = None
        if "userName" not in vars(self): self.userName = None
        if "password" not in vars(self): self.password = None
        if "newPassword_field" not in vars(self): self.newPassword_field = None
        if "roles" not in vars(self): self.roles = None
        if "propertiesHashMap" not in vars(self): self.propertiesHashMap = None
    

    def __init__(self):
        AuthenticationTag._java_defaults(self)
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(AuthenticationTag, self).__init__()
        AuthenticationTag._init_fields(self)
        stringUtil = StringUtil.getInstance()
        self.userName = stringUtil.EMPTY_STRING
        self.password = stringUtil.EMPTY_STRING
    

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
        self.newPassword_field = value
    

    @java_hints(values="BasicArrayList")
    def setRoles(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.roles = values
    

    # throws LicensingException
    def changePassword(self):
        from ab.admin.taghelpers.AuthenticationRequestHelperFactory import AuthenticationRequestHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = AuthenticationRequestHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            addressHelperClass = type(anyType)
            method = addressHelperClass.getMethod("changePassword", None)
            result = method.invoke(anyType, None)
            return result
        except LicensingException as e:
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "changePassword()", e)
            return False
    

    # throws LicensingException
    def newPassword(self):
        from ab.admin.taghelpers.AuthenticationRequestHelperFactory import AuthenticationRequestHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = AuthenticationRequestHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            addressHelperClass = type(anyType)
            method = addressHelperClass.getMethod("newPassword", None)
            result = method.invoke(anyType, None)
            return result
        except LicensingException as e:
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "newPassword()", e)
            return False
    

    # throws LicensingException
    def invalidateSession(self):
        from ab.admin.taghelpers.AuthenticationHelperFactory import AuthenticationHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = AuthenticationHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            addressHelperClass = type(anyType)
            method = addressHelperClass.getMethod("invalidateSession", None)
            resultInteger = method.invoke(anyType, None)
            return int(resultInteger)
        except LicensingException as e:
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "invalidateSession()", e)
            return TagSupport.SKIP_BODY
    

    # throws LicensingException
    def isSessionOld(self):
        from ab.admin.taghelpers.AuthenticationHelperFactory import AuthenticationHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = AuthenticationHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            helperClass = type(anyType)
            method = helperClass.getMethod("isSessionOld", None)
            resultBoolean = method.invoke(anyType, None)
            return resultBoolean
        except LicensingException as e:
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "isSessionOld()", e)
            return False
    

    # throws LicensingException
    def isRoleValid(self):
        from ab.admin.taghelpers.AuthenticationRequestHelperFactory import AuthenticationRequestHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = AuthenticationRequestHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            addressHelperClass = type(anyType)
            methodParams = [type(self.userName), type(self.password), type(self.roles)]
            method = addressHelperClass.getMethod("isRoleValid", methodParams)
            methodArgs = [self.userName, self.password, self.roles]
            resultBoolean = method.invoke(anyType, methodArgs)
            return resultBoolean
        except LicensingException as e:
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "isRoleValid()", e)
            return False
    

    # throws LicensingException
    def validRole(self):
        from ab.admin.taghelpers.AuthenticationHelperFactory import AuthenticationHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = AuthenticationHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            addressHelperClass = type(anyType)
            method = addressHelperClass.getMethod("validRole", None)
            result = method.invoke(anyType, None)
            return result
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to set valid role"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "validRole()", e)
            return error
    

    # throws LicensingException
    def invalidRole(self):
        from ab.admin.taghelpers.AuthenticationHelperFactory import AuthenticationHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = AuthenticationHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            addressHelperClass = type(anyType)
            method = addressHelperClass.getMethod("invalidRole", None)
            result = method.invoke(anyType, None)
            return result
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to set role invalid"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "invalidRole()", e)
            return error
    

    # throws LicensingException
    def isAuthenticationSessionValid(self):
        from ab.admin.taghelpers.AuthenticationHelperFactory import AuthenticationHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = AuthenticationHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            addressHelperClass = type(anyType)
            methodParams = [type(self.roles)]
            method = addressHelperClass.getMethod("isAuthenticationSessionValid", methodParams)
            methodArgs = [self.roles]
            resultBoolean = method.invoke(anyType, methodArgs)
            return resultBoolean
        except LicensingException as e:
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "isAuthenticationSessionValid()", e)
            return False
    

    # throws LicensingException
    def processIfNewLogin(self):
        from ab.admin.taghelpers.AuthenticationHelperFactory import AuthenticationHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = AuthenticationHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            helperClass = type(anyType)
            methodParams = [type(self.userName), type(self.password)]
            method = helperClass.getMethod("processIfNewLogin", methodParams)
            methodArgs = [self.userName, self.password]
            resultBoolean = method.invoke(anyType, methodArgs)
            return resultBoolean
        except LicensingException as e:
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "processIfNewLogin()", e)
            return False
    

    # throws LicensingException
    def processInvalidation(self):
        from ab.admin.taghelpers.AuthenticationHelperFactory import AuthenticationHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = AuthenticationHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            addressHelperClass = type(anyType)
            method = addressHelperClass.getMethod("processInvalidation", None)
            resultBoolean = method.invoke(anyType, None)
            return resultBoolean
        except LicensingException as e:
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "isSetToInvalidate()", e)
            return False
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringUtil = StringUtil.getInstance()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                request = self.pageContext.getRequest()
                stringBuffer = StringMaker()
                stringBuffer.append(" Request URI: ")
                stringBuffer.append(request.getRequestURI())
                self.logUtil.putF(unicode(stringBuffer), self, self.tagStrings.DO_START_TAG)
            if self.command is not None:
                self.propertiesHashMap = StdUtil.getInstance().createHashMap()
                if java_compare_to(self.command, GLOBALS2.NEWPASSWORD) == 0:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                        self.logUtil.putF("New Password", self, self.tagStrings.DO_START_TAG)
                    if not (self.newPassword()):
                        self.pageContext.getOut().print_("New Password Request Failed.<p/>")
                        return self.EVAL_BODY_INCLUDE
                    else:
                        self.pageContext.getOut().print_("New Password Was Sent.<p/>")
                        return self.SKIP_BODY
                elif java_compare_to(self.command, GLOBALS2.CHANGEPASSWORD) == 0:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                        self.logUtil.putF("Change Password", self, self.tagStrings.DO_START_TAG)
                    if not (self.changePassword()):
                        self.pageContext.getOut().print_("Password Change Attempt Failed.<p/>")
                        return self.EVAL_BODY_INCLUDE
                    else:
                        self.pageContext.getOut().print_("Password Changed Successfully.<p/>")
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
                        if self.userName is not None and java_compare_to(self.userName, stringUtil.EMPTY_STRING) != 0 and self.password is not None and java_compare_to(self.password, stringUtil.EMPTY_STRING) != 0:
                            self.pageContext.getOut().print_("Sorry your username and/or password is invalid.<p/>")
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                        self.logUtil.putF(unicode(StringMaker().append("Major authentication error - userName: ").append(self.userName).append(" Password: ").append(self.password).append(" Command: ").append(self.command)), self, self.tagStrings.DO_START_TAG)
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
# from java.lang.reflect.Method import Method
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.JspTagException import JspTagException
# from javax.servlet.jsp.tagext.TagSupport import TagSupport
# from admin.taghelpers.AuthenticationHelperFactory import AuthenticationHelperFactory
# from admin.taghelpers.AuthenticationRequestHelperFactory import AuthenticationRequestHelperFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


