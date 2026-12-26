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
# package org.allbinary.business.installer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


#Warning you must have sql root access
class InitDb(object):

    def _init_fields(self):
        if "anyType" not in vars(self): self.anyType = None
        self.METHOD_CALL_GET_HOST_NAME = "getHostName"
        self.METHOD_CALL_ADD_USERS = "addUsers"
        self.METHOD_CALL_ADD_DATABASES = "addDatabases"
        self.METHOD_CALL_ADD_TABLES = "addTables"
        self.METHOD_CALL_TEMP_MAIN_PATH = "useTemporaryMainPath"
        self.METHOD_CALL_MAIN_PATH = "useNormalMainPath"

    def __init__(self, *args):
        if len(args) == 0:
            InitDb._constructor0(self, *args)
        elif len(args) == 1:
            InitDb._constructor1(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        InitDb._init_fields(self)
    

    @java_hints(dbConnectionInfo="DbConnectionInfo")
    def _constructor1(self, dbConnectionInfo):
        from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        InitDb._init_fields(self)
    

    @java_hints(anyType="object")
    def setHelper(self, anyType):
        self.anyType = anyType
    

    def getHelper(self):
        return self.anyType
    

    def getHostName(self):
        try:
            dynamicClass = type(self.anyType)
            method = dynamicClass.getMethod(self.METHOD_CALL_GET_HOST_NAME, None)
            result = method.invoke(self.anyType, None)
            return result
        except Exception as e:
            return None
    

    def addUsers(self):
        try:
            dynamicClass = type(self.anyType)
            method = dynamicClass.getMethod(self.METHOD_CALL_ADD_USERS, None)
            result = method.invoke(self.anyType, None)
            return result
        except Exception as e:
            return False
    

    def addDatabases(self):
        try:
            dynamicClass = type(self.anyType)
            method = dynamicClass.getMethod(self.METHOD_CALL_ADD_DATABASES, None)
            result = method.invoke(self.anyType, None)
            return result
        except Exception as e:
            return False
    

    def addTables(self):
        try:
            dynamicClass = type(self.anyType)
            method = dynamicClass.getMethod(self.METHOD_CALL_ADD_TABLES, None)
            result = method.invoke(self.anyType, None)
            return result
        except Exception as e:
            return False
    

    def useTemporaryMainPath(self):
        try:
            dynamicClass = type(self.anyType)
            method = dynamicClass.getMethod(self.METHOD_CALL_TEMP_MAIN_PATH, None)
            result = method.invoke(self.anyType, None)
            return result
        except Exception as e:
            return False
    

    def useNormalMainPath(self):
        try:
            dynamicClass = type(self.anyType)
            method = dynamicClass.getMethod(self.METHOD_CALL_MAIN_PATH, None)
            result = method.invoke(self.anyType, None)
            return result
        except Exception as e:
            return False
# from java.lang.reflect.Method import Method
# from org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException


