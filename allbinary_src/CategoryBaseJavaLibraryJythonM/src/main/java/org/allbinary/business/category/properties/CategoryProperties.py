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
# package org.allbinary.business.category.properties

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface


class CategoryProperties(CategoryPropertiesInterface):
    MAXDEPTH = 100

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "category" not in vars(self): self.category = None

    def __init__(self, *args):
        if len(args) == 1:
            CategoryProperties.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)):
            CategoryProperties._constructor1_1(self, *args)
        elif True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            CategoryProperties._constructor1_2(self, *args)
        else:
            CategoryProperties._constructor1_3(self, *args)
    

    @java_hints(name="str")
    def _constructor1_1(self, name):
        CategoryProperties._init_fields(self)
        self.category = name
    

    @java_hints(node="Node")
    def _constructor1_2(self, node):
        from ab.org.allbinary.business.category.CategoryUtil import CategoryUtil
        from ab.org.w3c.dom.Node import Node
        CategoryProperties._init_fields(self)
        self.category = CategoryUtil.getNameFromNode(node)
    

    @java_hints(categoryPropertiesHashMap="HashMap")
    def _constructor1_3(self, categoryPropertiesHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        CategoryProperties._init_fields(self)
        self.category = java_new_string(categoryPropertiesHashMap.get(CategoryData.getInstance().NAME))
    

    def isRealRoot(self):
        return False
    

    def isRoot(self):
        return False
    

    def getKey(self):
        return self.getValue()
    

    def getValue(self):
        return self.category
    

    # throws Exception
    @java_hints(categoryHierarchyInterface="CategoryHierarchyInterface")
    def getPath(self, categoryHierarchyInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        abPathData = AbPathData.getInstance()
        pathStringBuffer = StringMaker()
        list_ = BasicArrayListD()
        nextParentCategoryInterface = categoryHierarchyInterface.getParent()
        if self is not nextParentCategoryInterface.getProperties():
            depthIndex = 0
            while nextParentCategoryInterface is not None:
                if java_predicate(nextParentCategoryInterface.getProperties(), "isRealRoot"):
                    break
                if java_predicate(nextParentCategoryInterface.getProperties(), "isRoot"):
                    list_.addAt(0, unicode(nextParentCategoryInterface.getPath()))
                else:
                    pathStringBuffer.delete(0, pathStringBuffer.length())
                    list_.addAt(0, unicode(pathStringBuffer.append(abPathData.SEPARATOR).append(nextParentCategoryInterface.getProperties().getValue())))
                if nextParentCategoryInterface is nextParentCategoryInterface.getHierarchy().getParent():
                    break
                nextParentCategoryInterface = nextParentCategoryInterface.getHierarchy().getParent()
                depthIndex = depthIndex + 1 if depthIndex != 2147483647 else -2147483648
                if depthIndex > CategoryProperties.MAXDEPTH:
                    raise Exception("Probably Major Error")
        pathStringBuffer.delete(0, pathStringBuffer.length())
        pathStringBuffer.append(abPathData.SEPARATOR).append(self.getValue())
        size = list_.size()
        for index in range(0, size):
            pathStringBuffer.append(list_.get(index))
        pathStringBuffer.append(abPathData.SEPARATOR)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            self.logUtil.putF("path = " + (_js if [_js for _js in (unicode(pathStringBuffer),)][0] is not None else "null"), self, "getPath")
        return AbPath(unicode(pathStringBuffer), StringUtil.getInstance().EMPTY_STRING)
    

    def getFileName(self):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        return (_js if [_js for _js in (self.getValue(),)][0] is not None else "null") + (_js if [_js for _js in (AbPathData.getInstance().EXTENSION_SEP,)][0] is not None else "null") + (_js if [_js for _js in (CategoryData.getInstance().UNCRYPTED_EXTENSION,)][0] is not None else "null")
    

    # throws Exception
    def getWebAppPath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise Exception("Not Root")
    

    @java_hints(value="str")
    def setValue(self, value):
        self.category = value
    

    def isValid(self):
        from ab.org.allbinary.logic.communication.sql.AbSqlData import AbSqlData
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        returnBoolean = False
        if StringValidationUtil.getInstance().isValidRequired(self.category, 1, AbSqlData.MAXSTRING):
            returnBoolean = True
        return returnBoolean
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        categoryHashMap = StdUtil.getInstance().createHashMap()
        categoryHashMap.put(CategoryData.getInstance().NAME, self.category)
        return categoryHashMap
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        categoryVector = BasicArrayListD()
        categoryVector.add(self.category)
        return categoryVector
    

    # throws Exception
    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    # throws Exception
    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    # throws Exception
    def validationInfo(self):
        return None
# from java.util.HashMap import HashMap
# from org.allbinary.business.category.CategoryData import CategoryData
# from org.allbinary.business.category.CategoryInterface import CategoryInterface
# from org.allbinary.business.category.CategoryUtil import CategoryUtil
# from org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.sql.AbSqlData import AbSqlData
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


