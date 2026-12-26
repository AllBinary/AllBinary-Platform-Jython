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
# package org.allbinary.business.user.password

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import random
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class Password(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "password" not in vars(self): self.password = None
    

    @java_hints(password="str")
    def __init__(self, password):
        Password._init_fields(self)
        self.password = password
    

    @java_hints(value="str")
    def set(self, value):
        self.password = value
    

    def get(self):
        return self.password
    

    def isValid(self):
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        commonStrings = CommonStrings.getInstance()
        try:
            valid = True
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VALIDATION):
                self.logUtil.putF("Password: " + (self.password if self.password is not None else "null"), self, commonStrings.IS_VALID)
            if not (StringValidationUtil.getInstance().isValidRequired(self.password, 6, UserData.MAXLEN)):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VALIDATION):
                    self.logUtil.putF("Password is invalid", self, commonStrings.IS_VALID)
                valid = False
            return valid
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VALIDATIONERROR):
                self.logUtil.put("Failed to validate form", "Password", commonStrings.IS_VALID, e)
            return False
    

    def getValidationInfo(self):
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        if not (StringValidationUtil.getInstance().isValidRequired(self.password, 6, UserData.MAXLEN)):
            return "Please enter a Password with more than 6 characters.<br />"
        stringUtil = StringUtil.getInstance()
        return stringUtil.EMPTY_STRING
    

    @java_hints(secret="str")
    def toVector(self, secret):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.control.crypt.SuperCrypt import SuperCrypt
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.password = StringUtil.getInstance().getNonNull(self.password)
        random = random.Random().randrange(SuperCrypt.KEYMAX)
        vector = BasicArrayListD()
        vector.add(unicode(int(random)))
        vector.add(secret)
        vector.add(SuperCrypt(random).encrypt(self.password))
        return vector
    

    @java_hints(secret="str")
    def toHashMap(self, secret):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.control.crypt.SuperCrypt import SuperCrypt
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.password = StringUtil.getInstance().getNonNull(self.password)
        values = StdUtil.getInstance().createHashMap()
        random = random.Random().randrange(SuperCrypt.KEYMAX)
        values.put(EntryData.getInstance().ENCRYPTION, unicode(int(random)))
        values.put(UserData.SECRET, secret)
        values.put(UserData.PASSWORD, SuperCrypt(random).encrypt(self.password))
        return values
# from java.util.HashMap import HashMap
# from java.util.Random import Random
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.SuperCrypt import SuperCrypt
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


