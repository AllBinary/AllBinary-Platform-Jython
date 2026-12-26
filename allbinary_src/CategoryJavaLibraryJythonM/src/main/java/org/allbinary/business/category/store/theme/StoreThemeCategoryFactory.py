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
# package org.allbinary.business.category.store.theme

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.category.CategoryFactoryInterface import CategoryFactoryInterface


class StoreThemeCategoryFactory(CategoryFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "transformInfoInterface" not in vars(self): self.transformInfoInterface = None
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        StoreThemeCategoryFactory._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            self.logUtil.putF(self.commonStrings.START, self, "StoreCategoryFactory(TransformInfoInterface transformInfoInterface)")
        self.transformInfoInterface = transformInfoInterface
    

    def getRootInstance_j0(self):
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategory import StoreThemeCategory
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.business.category.properties.root.store.theme.RootStoreThemeCategoryPropertiesFactory import RootStoreThemeCategoryPropertiesFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            categoryPropertiesFactoryInterface = RootStoreThemeCategoryPropertiesFactory(self.transformInfoInterface)
            return StoreThemeCategory(self.transformInfoInterface, categoryPropertiesFactoryInterface, 0)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getRootInstance()", e)
            return None
    

    @java_hints(categoryAbPath="AbPath")
    def getRootInstance_j1(self, categoryAbPath):
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategory import StoreThemeCategory
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.CategoryUtil import CategoryUtil
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.business.category.properties.root.store.theme.RootStoreThemeCategoryPropertiesFactory import RootStoreThemeCategoryPropertiesFactory
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            level = CategoryUtil.getPathLevel(categoryAbPath)
            categoryPropertiesFactoryInterface = RootStoreThemeCategoryPropertiesFactory(self.transformInfoInterface, categoryAbPath)
            return StoreThemeCategory(self.transformInfoInterface, categoryPropertiesFactoryInterface, level)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getRootInstance(String)", e)
            return None

    def getRootInstance(self, *args):
        implementation = StoreThemeCategoryFactory.__dict__.get("getRootInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, StoreThemeCategoryFactory)(*args)
        return super(StoreThemeCategoryFactory, self).getRootInstance(*args)
    

    @java_hints(node="Node")
    def getRootInstanceFromNode(self, node):
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategory import StoreThemeCategory
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.CategoryUtil import CategoryUtil
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.business.category.properties.root.store.theme.RootStoreThemeCategoryPropertiesFactory import RootStoreThemeCategoryPropertiesFactory
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            categoryPropertiesFactoryInterface = RootStoreThemeCategoryPropertiesFactory(self.transformInfoInterface, node)
            categoryPath = AbPath(CategoryUtil.getNameFromNode(node), StringUtil.getInstance().EMPTY_STRING)
            level = CategoryUtil.getPathLevel(categoryPath)
            return StoreThemeCategory(self.transformInfoInterface, node, categoryPropertiesFactoryInterface, level)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getRootInstance(node)", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(categoryPath="str", level="int")
    def getInstance_j2_1(self, categoryPath, level):
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategory import StoreThemeCategory
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            categoryPropertiesFactoryInterface = CategoryPropertiesFactory(categoryPath)
            return StoreThemeCategory(self.transformInfoInterface, categoryPropertiesFactoryInterface, level)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstance(String, int)", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", categoryPath="str")
    def getInstance_j3_1(self, rootCategoryInterface, parentCategoryInterface, categoryPath):
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategory import StoreThemeCategory
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            categoryPropertiesFactoryInterface = CategoryPropertiesFactory(categoryPath)
            return StoreThemeCategory(self.transformInfoInterface, rootCategoryInterface, parentCategoryInterface, categoryPropertiesFactoryInterface)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstance(CategoryInterface, CategoryInterface , String, int)", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(node="Node", level="int")
    def getInstance_j2_2(self, node, level):
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategory import StoreThemeCategory
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            categoryPropertiesFactoryInterface = CategoryPropertiesFactory(node)
            return StoreThemeCategory(self.transformInfoInterface, categoryPropertiesFactoryInterface, level)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstance(Node, int)", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", node="Node")
    def getInstance_j3_2(self, rootCategoryInterface, parentCategoryInterface, node):
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategory import StoreThemeCategory
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            categoryPropertiesFactoryInterface = CategoryPropertiesFactory(node)
            return StoreThemeCategory(self.transformInfoInterface, rootCategoryInterface, parentCategoryInterface, categoryPropertiesFactoryInterface)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstance(CategoryInterface, CategoryInterface, Node, int)", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(categoryPropertiesHashMap="HashMap", level="int")
    def getInstance_j2_3(self, categoryPropertiesHashMap, level):
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategory import StoreThemeCategory
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            categoryPropertiesFactoryInterface = CategoryPropertiesFactory(categoryPropertiesHashMap)
            return StoreThemeCategory(self.transformInfoInterface, categoryPropertiesFactoryInterface, level)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstance(HashMap)", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", categoryPropertiesHashMap="HashMap")
    def getInstance_j3_3(self, rootCategoryInterface, parentCategoryInterface, categoryPropertiesHashMap):
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategory import StoreThemeCategory
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            categoryPropertiesFactoryInterface = CategoryPropertiesFactory(categoryPropertiesHashMap)
            return StoreThemeCategory(self.transformInfoInterface, rootCategoryInterface, parentCategoryInterface, categoryPropertiesFactoryInterface)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstance(CategoryInterface, CategoryInterface, HashMap)", e)
            return None

    def getInstance(self, *args):
        if len(args) == 2 and True and (args[0] is None or isinstance(args[0], basestring)) and isinstance(args[1], (int, long)) and not isinstance(args[1], bool):
            return StoreThemeCategoryFactory.__dict__["getInstance_j2_1"].__get__(self, StoreThemeCategoryFactory)(*args)
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)) and isinstance(args[1], (int, long)) and not isinstance(args[1], bool):
            return StoreThemeCategoryFactory.__dict__["getInstance_j2_2"].__get__(self, StoreThemeCategoryFactory)(*args)
        if len(args) == 2:
            return StoreThemeCategoryFactory.__dict__["getInstance_j2_3"].__get__(self, StoreThemeCategoryFactory)(*args)
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "CategoryInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "CategoryInterface" for base in type(args[1]).__mro__)) and (args[2] is None or isinstance(args[2], basestring)):
            return StoreThemeCategoryFactory.__dict__["getInstance_j3_1"].__get__(self, StoreThemeCategoryFactory)(*args)
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "CategoryInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "CategoryInterface" for base in type(args[1]).__mro__)) and (args[2] is None or any(base.__name__ == "Node" for base in type(args[2]).__mro__)):
            return StoreThemeCategoryFactory.__dict__["getInstance_j3_2"].__get__(self, StoreThemeCategoryFactory)(*args)
        if len(args) == 3:
            return StoreThemeCategoryFactory.__dict__["getInstance_j3_3"].__get__(self, StoreThemeCategoryFactory)(*args)
        implementation = StoreThemeCategoryFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, StoreThemeCategoryFactory)(*args)
        return super(StoreThemeCategoryFactory, self).getInstance(*args)
# from java.util.HashMap import HashMap
# from org.allbinary.business.category.CategoryInterface import CategoryInterface
# from org.allbinary.business.category.CategoryUtil import CategoryUtil
# from org.allbinary.business.category.properties.CategoryPropertiesFactory import CategoryPropertiesFactory
# from org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
# from org.allbinary.business.category.properties.root.store.theme.RootStoreThemeCategoryPropertiesFactory import RootStoreThemeCategoryPropertiesFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


