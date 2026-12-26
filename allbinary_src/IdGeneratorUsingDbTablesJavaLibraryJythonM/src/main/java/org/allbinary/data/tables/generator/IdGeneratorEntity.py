# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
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
# package org.allbinary.data.tables.generator

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.generator.IdGeneratorEntityInterface import IdGeneratorEntityInterface


@java_inherited_overloads
class IdGeneratorEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, IdGeneratorEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("tableName", None)
        vars(self).setdefault("tableData", None)
        vars(self).setdefault("NAME", None)
        vars(self).setdefault("VALUE", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tableName = "idgenerator"
        if "tableData" not in vars(self): self.tableData = None
        self.NAME = "NAME"
        self.VALUE = "VALUE"
    

    def __init__(self):
        IdGeneratorEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        super(IdGeneratorEntity, self).__init__(UserDbInitInfo())
        IdGeneratorEntity._init_fields(self)
        self.tableData = unicode(StringMaker().append(self.sqlStrings.CREATE_TABLE).append(self.tableName).append(self.sqlStrings.START).append(self.NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(self.VALUE).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(self.sqlStrings.PRIMARY_KEY).append(self.NAME).append(self.sqlStrings.END))
        java_super_call(super(IdGeneratorEntity, self), "setTableName", self.tableName)
    

    # throws Exception
    @java_hints(name="str")
    def get(self, name):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        keysAndValues = StdUtil.getInstance().createHashMap()
        keysAndValues.put(self.NAME, name)
        hashMap = java_super_call(super(IdGeneratorEntity, self), "getRow", keysAndValues)
        if java_compare_to((hashMap.get(self.NAME)), name) != 0:
            raise Exception("results do not match")
        value = hashMap.get(self.VALUE)
        return java_parse_int(value, 10, 64)
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            java_super_call(super(IdGeneratorEntity, self), "insert", values)
            self.logUtil.putF(self.commonStrings.SUCCESS, self, self.INSERT)
        except Exception as e:
            self.logUtil.put(self.commonStrings.FAILURE, self, self.INSERT, e)
    

    @java_hints(value="str")
    def delete(self, value):
        try:
            java_super_call(super(IdGeneratorEntity, self), "deleteWhere", self.NAME, value)
            self.logUtil.putF(self.commonStrings.SUCCESS, self, self.commonStrings.delete)
        except Exception as e:
            self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.delete, e)
    

    @java_hints(name="str", value="int")
    def update_j2(self, name, value):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        map = StdUtil.getInstance().createHashMap()
        map.put(self.NAME, name)
        map.put(self.VALUE, unicode(value))
        self.update(map)
    

    @java_hints(hashMap="HashMap")
    def update_j1(self, hashMap):
        from ab.java.util.HashMap import HashMap
        java_super_call(super(IdGeneratorEntity, self), "updateWhere", self.NAME, hashMap.get(self.NAME), hashMap)

    def update(self, *args):
        implementation = IdGeneratorEntity.__dict__.get("update_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, IdGeneratorEntity)(*args)
        return super(IdGeneratorEntity, self).update(*args)
    

    def createTable(self):
        returnStr = java_super_call(super(IdGeneratorEntity, self), "createTable", self.tableData)
        return returnStr
    

    def dropTable(self):
        return java_super_call(super(IdGeneratorEntity, self), "dropTable")
    

    @java_hints(key="str", value="str")
    def deleteWhere(self, key, value):
        java_super_call(super(IdGeneratorEntity, self), "deleteWhere", key, value)
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker


