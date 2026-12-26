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
# package org.allbinary.business.user.username

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class UserName(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "userName" not in vars(self): self.userName = None

    def __init__(self, *args):
        if len(args) == 0:
            UserName._constructor0(self, *args)
        elif len(args) == 1:
            UserName._constructor1(self, *args)
    

    @staticmethod
    def getInstance():
        return UserName.instance
    

    def _constructor0(self):
        UserName._init_fields(self)
    

    @java_hints(hashMap="HashMap")
    def _constructor1(self, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserData import UserData
        UserName._init_fields(self)
        self.userName = hashMap.get(UserData.USERNAME)
    

    def isValid_j0(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return self.isValid(self.userName)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put("Failed to validate form", self, "isUserNameValid()", e)
            return False
    

    def get(self):
        return self.userName
    

    @java_hints(aUserName="str")
    def isValid_j1(self, aUserName):
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        commonStrings = CommonStrings.getInstance()
        try:
            booleanFactory = BooleanFactory.getInstance()
            valid = booleanFactory.TRUE
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VALIDATION):
                self.logUtil.putF("UserName: " + (aUserName if aUserName is not None else "null"), self, commonStrings.IS_VALID)
            if not (StringValidationUtil.getInstance().isValidRequired(aUserName, 5, UserData.MAXLEN)):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VALIDATION):
                    self.logUtil.putF("UserName is invalid", self, commonStrings.IS_VALID)
                valid = booleanFactory.FALSE
            return valid
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put("Failed to validate form", self, commonStrings.IS_VALID, e)
            return False

    def isValid(self, *args):
        implementation = UserName.__dict__.get("isValid_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, UserName)(*args)
        return super(UserName, self).isValid(*args)
    

    @staticmethod
    @java_hints(aUserName="str")
    def getValidationInfo(aUserName):
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        if not (StringValidationUtil.getInstance().isValidRequired(aUserName, 5, UserData.MAXLEN)):
            return "Please enter a User Name with more than 5 characters.<br/>"
        return StringUtil.getInstance().EMPTY_STRING
# from java.util.HashMap import HashMap
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _UserName_instance():
    return UserName()

lazy_static(UserName, "instance", _UserName_instance)

