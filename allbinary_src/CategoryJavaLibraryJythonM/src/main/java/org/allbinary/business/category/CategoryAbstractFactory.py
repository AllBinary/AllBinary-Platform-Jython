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
# package org.allbinary.business.category

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.category.CategoryFactoryInterface import CategoryFactoryInterface


class CategoryAbstractFactory(CategoryFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
    

    def __init__(self):
        CategoryAbstractFactory._init_fields(self)
    

    def getRootInstance_j0(self):
        raise RuntimeError()
    

    @java_hints(categoryAbPath="AbPath")
    def getRootInstance_j1(self, categoryAbPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise RuntimeError()

    def getRootInstance(self, *args):
        implementation = CategoryAbstractFactory.__dict__.get("getRootInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, CategoryAbstractFactory)(*args)
        return super(CategoryAbstractFactory, self).getRootInstance(*args)
    

    @java_hints(node="Node")
    def getRootInstanceFromNode(self, node):
        from ab.org.w3c.dom.Node import Node
        raise RuntimeError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(categoryName="str")
    def getInstance_j1_1(self, categoryName):
        from ab.org.allbinary.business.category.Category import Category
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
                self.logUtil.putF(self.commonStrings.START, self, "getInstance(String)")
            categoryPropertiesFactoryInterface = CategoryPropertiesFactory(categoryName)
            return Category(categoryPropertiesFactoryInterface)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstance(String, int)", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", categoryName="str")
    def getInstance_j3_1(self, rootCategoryInterface, parentCategoryInterface, categoryName):
        from ab.org.allbinary.business.category.Category import Category
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
                self.logUtil.putF(self.commonStrings.START, self, "getInstance(CategoryInterface, CategoryInterface, String)")
            categoryPropertiesFactoryInterface = CategoryPropertiesFactory(categoryName)
            return Category(rootCategoryInterface, parentCategoryInterface, categoryPropertiesFactoryInterface)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstance(CategoryInterface, CategoryInterface , String, int)", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(node="Node")
    def getInstance_j1_2(self, node):
        from ab.org.allbinary.business.category.Category import Category
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
                self.logUtil.putF(self.commonStrings.START, self, "getInstance(Node)")
            categoryPropertiesFactoryInterface = CategoryPropertiesFactory(node)
            return Category(categoryPropertiesFactoryInterface)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstance(Node, int)", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", node="Node")
    def getInstance_j3_2(self, rootCategoryInterface, parentCategoryInterface, node):
        from ab.org.allbinary.business.category.Category import Category
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
                self.logUtil.putF(self.commonStrings.START, self, "getInstance(CategoryInterface, CategoryInterface, Node)")
            categoryPropertiesFactoryInterface = CategoryPropertiesFactory(node)
            return Category(rootCategoryInterface, parentCategoryInterface, categoryPropertiesFactoryInterface)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstance(CategoryInterface, CategoryInterface, Node, int)", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", categoryPropertiesHashMap="HashMap")
    def getInstance_j3_3(self, rootCategoryInterface, parentCategoryInterface, categoryPropertiesHashMap):
        from ab.org.allbinary.business.category.Category import Category
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
                self.logUtil.putF(self.commonStrings.START, self, "getInstance(CategoryInterface, CategoryInterface, HashMap)")
            categoryPropertiesFactoryInterface = CategoryPropertiesFactory(categoryPropertiesHashMap)
            return Category(rootCategoryInterface, parentCategoryInterface, categoryPropertiesFactoryInterface)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstance(CategoryInterface, CategoryInterface, HashMap)", e)
            return None

    def getInstance(self, *args):
        if len(args) == 1 and True and (args[0] is None or isinstance(args[0], basestring)):
            return CategoryAbstractFactory.__dict__["getInstance_j1_1"].__get__(self, CategoryAbstractFactory)(*args)
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "CategoryInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "CategoryInterface" for base in type(args[1]).__mro__)) and (args[2] is None or isinstance(args[2], basestring)):
            return CategoryAbstractFactory.__dict__["getInstance_j3_1"].__get__(self, CategoryAbstractFactory)(*args)
        if len(args) == 1:
            return CategoryAbstractFactory.__dict__["getInstance_j1_2"].__get__(self, CategoryAbstractFactory)(*args)
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "CategoryInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "CategoryInterface" for base in type(args[1]).__mro__)) and (args[2] is None or any(base.__name__ == "Node" for base in type(args[2]).__mro__)):
            return CategoryAbstractFactory.__dict__["getInstance_j3_2"].__get__(self, CategoryAbstractFactory)(*args)
        if len(args) == 3:
            return CategoryAbstractFactory.__dict__["getInstance_j3_3"].__get__(self, CategoryAbstractFactory)(*args)
        implementation = CategoryAbstractFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, CategoryAbstractFactory)(*args)
        return super(CategoryAbstractFactory, self).getInstance(*args)
# from java.util.HashMap import HashMap
# from org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
# from org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


