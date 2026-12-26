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
# package org.allbinary.business.init

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.business.init.InitSql import InitSql


@java_inherited_overloads
class InitInfoEntity(InitSql):
    def _java_defaults(self):
        vars(self).setdefault("NAME", None)
        vars(self).setdefault("NOTHING", None)
        vars(self).setdefault("tableName", None)
        vars(self).setdefault("tableData", None)
        vars(self).setdefault("NOT_IN_DB", None)
        vars(self).setdefault("METHOD_GET", None)
        vars(self).setdefault("METHOD_IS", None)
        vars(self).setdefault("METHOD_ADD", None)
        vars(self).setdefault("CREATED_SUCCESS", None)
        vars(self).setdefault("FAILED_TO_CREATE", None)

    def _init_fields(self):
        self.NAME = "InitInfoEntity"
        self.NOTHING = "NOTHING"
        self.tableName = "initdata"
        if "tableData" not in vars(self): self.tableData = None
        self.NOT_IN_DB = "Not In DB"
        self.METHOD_GET = "get()"
        self.METHOD_IS = "is()"
        self.METHOD_ADD = "add()"
        self.CREATED_SUCCESS = " Created Successfully"
        self.FAILED_TO_CREATE = "Failed to create "
    

    def __init__(self):
        InitInfoEntity._java_defaults(self)
        from ab.org.allbinary.business.init.InitInfo import InitInfo
        from ab.org.allbinary.business.init.InitInfo import InitInfo
        from ab.org.allbinary.business.init.InitInfo import InitInfo
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        super(InitInfoEntity, self).__init__(UserDbInitInfo())
        InitInfoEntity._init_fields(self)
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE)
        stringBuffer.append(self.tableName)
        stringBuffer.append(self.sqlStrings.START)
        stringBuffer.append(self.NOTHING)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(InitInfo.getInstance().TESTING)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(InitInfo.getInstance().TESTHTMLPATH)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(InitInfo.getInstance().MAINPATH)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.sqlStrings.PRIMARY_KEY)
        stringBuffer.append(self.NOTHING)
        stringBuffer.append(self.sqlStrings.END)
        self.tableData = unicode(stringBuffer)
        self.setTable(self.tableName)
    

    def get(self):
        from ab.org.allbinary.business.init.InitInfo import InitInfo
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            keyAndValue = StdUtil.getInstance().createHashMap()
            keyAndValue.put(self.NOTHING, self.NOTHING)
            hashMap = self.getRow(keyAndValue)
            if hashMap is not None:
                InitInfo.getInstance().set(hashMap)
                return True
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADER):
                    PreLogUtil.put(self.NOT_IN_DB, self.NAME, self.METHOD_GET)
                return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                PreLogUtil.putOE(self.commonStrings.EXCEPTION, self.NAME, self.METHOD_GET, e)
            return False
    

    def is_(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            keyAndValue = StdUtil.getInstance().createHashMap()
            keyAndValue.put(self.NOTHING, self.NOTHING)
            hashMap = self.getRow(keyAndValue)
            if hashMap is not None:
                return True
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADER):
                    PreLogUtil.put(self.NOT_IN_DB, self.NAME, self.METHOD_IS)
                return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                PreLogUtil.putOE(self.commonStrings.EXCEPTION, self.NAME, self.METHOD_IS, e)
            return False
    

    def update(self):
        from ab.org.allbinary.business.init.InitInfo import InitInfo
        self.updateWhere(self.NOTHING, self.NOTHING, InitInfo.getInstance().toHashMap())
    

    def add(self):
        from ab.org.allbinary.business.init.InitInfo import InitInfo
        from ab.org.allbinary.business.init.InitInfo import InitInfo
        from ab.org.allbinary.business.init.InitInfo import InitInfo
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            values = BasicArrayListD()
            values.add(self.NOTHING)
            values.add(InitInfo.getInstance().getTesting())
            values.add(InitInfo.getInstance().getTestHtmlPath())
            values.add(InitInfo.getInstance().getMainPath())
            self.insert(values)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                PreLogUtil.putOE(self.commonStrings.EXCEPTION, self.NAME, self.METHOD_ADD, e)
    

    def createTable(self):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if java_super_call(super(InitInfoEntity, self), "createTable", self.tableData):
            return (self.tableName if self.tableName is not None else "null") + (self.CREATED_SUCCESS if self.CREATED_SUCCESS is not None else "null")
        else:
            stringBuffer = StringMaker()
            stringBuffer.append(self.FAILED_TO_CREATE)
            stringBuffer.append(self.tableData)
            stringBuffer.append(AbPathData.getInstance().EXTENSION_SEP)
            return unicode(stringBuffer)
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker


