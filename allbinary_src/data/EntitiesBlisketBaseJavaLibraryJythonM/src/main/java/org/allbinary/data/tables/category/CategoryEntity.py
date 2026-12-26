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
# package org.allbinary.data.tables.category

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.category.CategoryEntityInterface import CategoryEntityInterface


@java_inherited_overloads
class CategoryEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, CategoryEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("tableName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tableName = "categories"

    def __init__(self, *args):
        if len(args) == 1:
            CategoryEntity._constructor1(self, *args)
        elif len(args) == 0:
            CategoryEntity._constructor0(self, *args)
    

    @java_hints(categoryFactoryInterface="CategoryFactoryInterface")
    def _constructor1(self, categoryFactoryInterface):
        CategoryEntity._java_defaults(self)
        from ab.org.allbinary.business.category.CategoryFactoryInterface import CategoryFactoryInterface
        from ab.org.allbinary.business.init.db.InventoryDbInitInfo import InventoryDbInitInfo
        super(CategoryEntity, self).__init__(InventoryDbInitInfo())
        CategoryEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    def _constructor0(self):
        CategoryEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.InventoryDbInitInfo import InventoryDbInitInfo
        super(CategoryEntity, self).__init__(InventoryDbInitInfo())
        CategoryEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(category="Category")
    def insert_j1_1(self, category):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.category.Category import Category
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            categoryVector = category.toVector()
            values = BasicArrayListD()
            values.add(categoryVector.get(0))
            values.add(categoryVector.get(1))
            java_super_call(super(CategoryEntity, self), "insert", values)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.INSERT)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.INSERT, e)
    

    @java_hints(value="str")
    def delete(self, value):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(CategoryEntity, self), "deleteWhere", CategoryData.getInstance().NAME, value)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.commonStrings.delete)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.delete, e)
    

    def createTableStatement(self):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE)
        stringBuffer.append(self.tableName)
        stringBuffer.append(self.sqlStrings.START)
        stringBuffer.append(CategoryData.getInstance().NAME)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(CategoryData.getInstance().LEVEL)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(self.sqlStrings.PRIMARY_KEY)
        stringBuffer.append(CategoryData.getInstance().NAME)
        stringBuffer.append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        return java_super_call(super(CategoryEntity, self), "createTable", self.createTableStatement())
    

    @java_hints(updatedValues="HashMap")
    def update(self, updatedValues):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        java_super_call(super(CategoryEntity, self), "updateWhere", CategoryData.getInstance().NAME, updatedValues.get(CategoryData.getInstance().NAME), updatedValues)
    

    def dropTable(self):
        return java_super_call(super(CategoryEntity, self), "dropTable")
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(values="BasicArrayList")
    def insert_j1_2(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        java_super_call(super(CategoryEntity, self), "insert", values)

    def insert(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "Category" for base in type(args[0]).__mro__)):
            return CategoryEntity.__dict__["insert_j1_1"].__get__(self, CategoryEntity)(*args)
        if len(args) == 1:
            return CategoryEntity.__dict__["insert_j1_2"].__get__(self, CategoryEntity)(*args)
        implementation = CategoryEntity.__dict__.get("insert_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, CategoryEntity)(*args)
        return super(CategoryEntity, self).insert(*args)
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.category.Category import Category
# from org.allbinary.business.category.CategoryData import CategoryData
# from org.allbinary.business.category.CategoryFactoryInterface import CategoryFactoryInterface
# from org.allbinary.business.init.db.InventoryDbInitInfo import InventoryDbInitInfo
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


