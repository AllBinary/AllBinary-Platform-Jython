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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading
from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface


class Category(CategoryInterface):
    NOT_ROOT = "This is not the root so it has no file path."
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "categoryHierarchyInterface" not in vars(self): self.categoryHierarchyInterface = None
        if "categoryPropertiesInterface" not in vars(self): self.categoryPropertiesInterface = None
        self.childCategoryVector = BasicArrayListD()
        self.typeVector = BasicArrayListD()
        self.PROPERTIES = int(1)
        self.CATEGORY = int(0)

    def __init__(self, *args):
        if len(args) == 1:
            Category._constructor1(self, *args)
        elif len(args) == 2:
            Category._constructor2(self, *args)
        elif len(args) == 3:
            Category._constructor3(self, *args)
    

    @java_hints(categoryPropertiesFactoryInterface="CategoryPropertiesFactoryInterface")
    def _constructor1(self, categoryPropertiesFactoryInterface):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchy import CategoryHierarchy
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        Category._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            self.logUtil.putF(self.commonStrings.CONSTRUCTOR, self, "Category(CategoryPropertiesFactoryInterface)")
        self.categoryPropertiesInterface = categoryPropertiesFactoryInterface.getInstance()
        self.categoryHierarchyInterface = CategoryHierarchy(self, self)
        self.log()
    

    @java_hints(categoryPropertiesFactoryInterface="CategoryPropertiesFactoryInterface", level="int")
    def _constructor2(self, categoryPropertiesFactoryInterface, level):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchy import CategoryHierarchy
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        Category._init_fields(self)
        self.categoryPropertiesInterface = categoryPropertiesFactoryInterface.getInstance()
        self.categoryHierarchyInterface = CategoryHierarchy(self, self, level)
        self.log()
    

    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", categoryPropertiesFactoryInterface="CategoryPropertiesFactoryInterface")
    def _constructor3(self, rootCategoryInterface, parentCategoryInterface, categoryPropertiesFactoryInterface):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchy import CategoryHierarchy
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        Category._init_fields(self)
        self.categoryPropertiesInterface = categoryPropertiesFactoryInterface.getInstance()
        self.categoryHierarchyInterface = CategoryHierarchy(rootCategoryInterface, parentCategoryInterface)
        self.log()
    

    # throws Exception
    def getKey(self):
        return self.categoryPropertiesInterface.getKey()
    

    # throws Exception
    def getRootFilePath(self):
        from ab.org.allbinary.business.category.properties.root.RootCategoryPropertiesInterface import RootCategoryPropertiesInterface
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        rootAbPath = AbPath(Category.NOT_ROOT, StringUtil.getInstance().EMPTY_STRING)
        categoryInterface = self.categoryHierarchyInterface.getRoot()
        if java_predicate(categoryInterface.getProperties(), "isRoot"):
            rootCategoryPropertiesInterface = categoryInterface.getProperties()
            rootAbPath = rootCategoryPropertiesInterface.getRootFilePath()
        return rootAbPath
    

    # throws Exception
    def getFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbPath((_js if [_js for _js in (unicode(self.getRootFilePath()),)][0] is not None else "null") + (_js if [_js for _js in (unicode(self.getProperties().getPath(self.getHierarchy())),)][0] is not None else "null"), self.getProperties().getFileName())
    

    # throws Exception
    def getWebAppPath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        categoryInterface = self.categoryHierarchyInterface.getRoot()
        return categoryInterface.getProperties().getWebAppPath()
    

    # throws Exception
    def getPath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return self.categoryPropertiesInterface.getPath(self.categoryHierarchyInterface)
    

    @java_hints(categoryPropertiesInterface="CategoryPropertiesInterface")
    def addChildProperty(self, categoryPropertiesInterface):
        with self._lock:
            return Category.__dict__["_addChildProperty_unlocked"].__get__(self, Category)(categoryPropertiesInterface)

    @java_hints(categoryPropertiesInterface="CategoryPropertiesInterface")
    def _addChildProperty_unlocked(self, categoryPropertiesInterface):
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        self.typeVector.add(self.PROPERTIES)
        return self.childCategoryVector.add(categoryPropertiesInterface)
    

    @java_hints(categoryInterface="CategoryInterface")
    def addChild(self, categoryInterface):
        with self._lock:
            return Category.__dict__["_addChild_unlocked"].__get__(self, Category)(categoryInterface)

    @java_hints(categoryInterface="CategoryInterface")
    def _addChild_unlocked(self, categoryInterface):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        self.removeDuplicateChild(categoryInterface)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            self.logUtil.putF("adding", self, "addChild")
        childCategoryHierarchyInterface = categoryInterface.getHierarchy()
        childCategoryHierarchyInterface.setParent(self)
        childCategoryHierarchyInterface.setRoot(self.getHierarchy().getRoot())
        categoryInterface.setHierarchy(childCategoryHierarchyInterface)
        self.typeVector.add(self.CATEGORY)
        return self.childCategoryVector.add(categoryInterface)
    

    def getChildNodes(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.childCategoryVector
    

    @java_hints(categoryInterface="CategoryInterface")
    def removeChild(self, categoryInterface):
        with self._lock:
            return Category.__dict__["_removeChild_unlocked"].__get__(self, Category)(categoryInterface)

    @java_hints(categoryInterface="CategoryInterface")
    def _removeChild_unlocked(self, categoryInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        removalVector = BasicArrayListD()
        bool_return = False
        size = self.childCategoryVector.size()
        for index in range(0, size):
            if self.CATEGORY == self.typeVector.get(index):
                anyType = self.childCategoryVector.get(index)
                currentCategoryInterface = anyType
                if java_compare_to(currentCategoryInterface.getProperties().getValue(), categoryInterface.getProperties().getValue()) == 0:
                    removalVector.add(currentCategoryInterface)
                    bool_return = True
        self.removal(removalVector)
        return bool_return
    

    @java_hints(removalVector="BasicArrayList")
    def removal(self, removalVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        removalSize = removalVector.size()
        for index in range(0, removalSize):
            anyType = removalVector.get(index)
            objectIndex = self.childCategoryVector.indexOf(anyType)
            self.typeVector.remove(objectIndex)
            self.childCategoryVector.remove(objectIndex)
    

    @java_hints(categoryInterface="CategoryInterface")
    def removeDuplicateChild(self, categoryInterface):
        with self._lock:
            return Category.__dict__["_removeDuplicateChild_unlocked"].__get__(self, Category)(categoryInterface)

    @java_hints(categoryInterface="CategoryInterface")
    def _removeDuplicateChild_unlocked(self, categoryInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        removalVector = BasicArrayListD()
        bool_return = False
        size = self.childCategoryVector.size()
        for index in range(0, size):
            anyType = self.childCategoryVector.get(index)
            if self.PROPERTIES == self.typeVector.get(index):
                categoryPropertiesInterface = anyType
                if java_compare_to(categoryInterface.getProperties().getValue(), categoryPropertiesInterface.getValue()) == 0:
                    removalVector.add(categoryPropertiesInterface)
                    bool_return = True
                    break
            elif self.CATEGORY == self.typeVector.get(index):
                existingCategoryInterface = anyType
                categoryPropertiesInterface = existingCategoryInterface.getProperties()
                if java_compare_to(categoryInterface.getProperties().getValue(), categoryPropertiesInterface.getValue()) == 0:
                    removalVector.add(existingCategoryInterface)
                    bool_return = True
                    break
        self.removal(removalVector)
        return bool_return
    

    # throws Exception
    def isLeaf(self):
        if self.childCategoryVector is None:
            raise Exception("Category Error")
        if self.childCategoryVector.size() == 0:
            return True
        else:
            return False
    

    def getProperties(self):
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        return self.categoryPropertiesInterface
    

    @java_hints(categoryPropertiesInterface="CategoryPropertiesInterface")
    def setProperties(self, categoryPropertiesInterface):
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        self.categoryPropertiesInterface = categoryPropertiesInterface
    

    def getHierarchy(self):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        return self.categoryHierarchyInterface
    

    @java_hints(categoryHierarchyInterface="CategoryHierarchyInterface")
    def setHierarchy(self, categoryHierarchyInterface):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        self.categoryHierarchyInterface = categoryHierarchyInterface
    

    # throws Exception
    def isValid(self):
        with self._lock:
            return Category.__dict__["_isValid_unlocked"].__get__(self, Category)()

    def _isValid_unlocked(self):
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        if not (java_predicate(self.categoryPropertiesInterface, "isValid")):
            return False
        size = self.childCategoryVector.size()
        for index in range(0, size):
            anyType = self.childCategoryVector.get(index)
            if self.PROPERTIES == self.typeVector.get(index):
                categoryPropertiesInterface = anyType
                if not (java_predicate(categoryPropertiesInterface, "isValid")):
                    return False
            elif self.CATEGORY == self.typeVector.get(index):
                categoryInterface = anyType
                if not (java_predicate(categoryInterface, "isValid")):
                    return False
        return True
    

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
    

    # throws Exception
    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        categoryHashMap = self.categoryPropertiesInterface.toHashMap()
        return categoryHashMap
    

    # throws Exception
    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        categoryVector = self.categoryPropertiesInterface.toVector()
        categoryVector.add(self.childCategoryVector)
        return categoryVector
    

    # throws Exception
    def log(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            stringBuffer = StringMaker()
            stringBuffer.append("Category Name: ")
            stringBuffer.append(self.categoryPropertiesInterface.getValue())
            stringBuffer.append("\nPath = ")
            stringBuffer.append(unicode(self.getPath()))
            stringBuffer.append("\nFile Path: ")
            stringBuffer.append(unicode(self.getFilePath()))
            self.logUtil.putF(unicode(stringBuffer), self, "log()")
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.category.hierarchy.CategoryHierarchy import CategoryHierarchy
# from org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
# from org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
# from org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
# from org.allbinary.business.category.properties.root.RootCategoryPropertiesInterface import RootCategoryPropertiesInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


