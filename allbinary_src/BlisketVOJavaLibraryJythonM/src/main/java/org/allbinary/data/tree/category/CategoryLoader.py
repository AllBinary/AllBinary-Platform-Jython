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
# package org.allbinary.data.tree.category

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.category.CategoryModifierTree import CategoryModifierTree
from ab.org.allbinary.data.tree.category.CategoryLoaderInterface import CategoryLoaderInterface


@java_inherited_overloads
class CategoryLoader(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CategoryModifierTree, CategoryLoaderInterface))
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @java_hints(categoryFactoryInterface="CategoryFactoryInterface")
    def __init__(self, categoryFactoryInterface):
        CategoryLoader._java_defaults(self)
        from ab.org.allbinary.business.category.CategoryFactoryInterface import CategoryFactoryInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(CategoryLoader, self).__init__(categoryFactoryInterface)
        CategoryLoader._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            self.logUtil.putF(self.commonStrings.START, self, "CategoryLoader(CategoryFactoryInterface categoryFactoryInterface)")
    

    @java_hints(categoryInterface="CategoryInterface")
    def getDoc(self, categoryInterface):
        with self._lock:
            return CategoryLoader.__dict__["_getDoc_unlocked"].__get__(self, CategoryLoader)(categoryInterface)

    @java_hints(categoryInterface="CategoryInterface")
    def _getDoc_unlocked(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if categoryInterface.getProperties().getPath(categoryInterface.getHierarchy()) is not None:
                if categoryInterface.getHierarchy().getLevel() == 1:
                    rootAbFile = AbFile.createAbFileFromAbPath(categoryInterface.getRootFilePath())
                    if not (java_predicate(rootAbFile, "isDirectory")):
                        rootAbFile.mkdirs()
                        if not (java_predicate(rootAbFile, "isDirectory")):
                            raise Exception("Could Not Create Directory")
                        self.save(categoryInterface)
                fileAbPath = categoryInterface.getFilePath()
                cryptFileReader = CryptFileReader(CategoryData.getInstance().UNCRYPTED_EXTENSION, CategoryData.getInstance().ENCRYPTED_EXTENSION)
                document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(cryptFileReader.get(fileAbPath))
                return document
            else:
                raise Exception("Null Category")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                try:
                    categoryInterface.log()
                except Exception as e2:
                    self.logUtil.put("Could Not Log Category", self, "getDoc", e)
                self.logUtil.put(self.commonStrings.FAILURE, self, "getDoc", e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(categoryInterface="CategoryInterface")
    def get_j1_1(self, categoryInterface):
        with self._lock:
            return CategoryLoader.__dict__["_get_j1_1_unlocked"].__get__(self, CategoryLoader)(categoryInterface)

    @java_hints(categoryInterface="CategoryInterface")
    def _get_j1_1_unlocked(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            document = self.getDoc(categoryInterface)
            categoryNode = DomSearchHelper.getNode(CategoryData.getInstance().NAME, document.getChildNodes())
            return self.addProperties(categoryInterface, categoryNode.getChildNodes())
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.GET, e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(document="Document")
    def get_j1_2(self, document):
        with self._lock:
            return CategoryLoader.__dict__["_get_j1_2_unlocked"].__get__(self, CategoryLoader)(document)

    @java_hints(document="Document")
    def _get_j1_2_unlocked(self, document):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            categoryNode = DomSearchHelper.getNode(CategoryData.getInstance().NAME, document.getChildNodes())
            loadedCategoryInterface = self.categoryFactoryInterface.getRootInstanceFromNode(categoryNode)
            return self.addProperties(loadedCategoryInterface, categoryNode.getChildNodes())
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.GET, e)
            return None

    def get(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "CategoryInterface" for base in type(args[0]).__mro__)):
            return CategoryLoader.__dict__["get_j1_1"].__get__(self, CategoryLoader)(*args)
        if len(args) == 1:
            return CategoryLoader.__dict__["get_j1_2"].__get__(self, CategoryLoader)(*args)
        implementation = CategoryLoader.__dict__.get("get_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, CategoryLoader)(*args)
        return super(CategoryLoader, self).get(*args)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(categoryInterface="CategoryInterface")
    def getAll_j1_1(self, categoryInterface):
        with self._lock:
            return CategoryLoader.__dict__["_getAll_j1_1_unlocked"].__get__(self, CategoryLoader)(categoryInterface)

    @java_hints(categoryInterface="CategoryInterface")
    def _getAll_j1_1_unlocked(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            document = self.getDoc(categoryInterface)
            return (getattr(self, "getAll_j1_2", self.getAll) if type(self).__name__ == "CategoryLoader" else self.getAll)(document)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.GET, e)
            return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(document="Document")
    def getAll_j1_2(self, document):
        with self._lock:
            return CategoryLoader.__dict__["_getAll_j1_2_unlocked"].__get__(self, CategoryLoader)(document)

    @java_hints(document="Document")
    def _getAll_j1_2_unlocked(self, document):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            categoryNode = DomSearchHelper.getNode(CategoryData.getInstance().NAME, document.getChildNodes())
            loadedCategoryInterface = self.categoryFactoryInterface.getRootInstanceFromNode(categoryNode)
            return self.addProperties(loadedCategoryInterface, categoryNode.getChildNodes())
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.GET, e)
            return None
    

    @java_hints(parentCategoryInterface="CategoryInterface", categoryNodeList="NodeList")
    def getAll_j2(self, parentCategoryInterface, categoryNodeList):
        with self._lock:
            return CategoryLoader.__dict__["_getAll_j2_unlocked"].__get__(self, CategoryLoader)(parentCategoryInterface, categoryNodeList)

    @java_hints(parentCategoryInterface="CategoryInterface", categoryNodeList="NodeList")
    def _getAll_j2_unlocked(self, parentCategoryInterface, categoryNodeList):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if categoryNodeList is not None:
                index = 0
                while index < categoryNodeList.getLength():
                    categoryNode = categoryNodeList.item(index)
                    if categoryNode is not None and java_compare_to(categoryNode.getNodeName(), CategoryData.getInstance().NAME) == 0:
                        categoryInterface = (getattr(self.categoryFactoryInterface, "getInstance_j3_2", self.categoryFactoryInterface.getInstance) if type(self.categoryFactoryInterface).__name__ == "CategoryFactoryInterface" else self.categoryFactoryInterface.getInstance)(parentCategoryInterface.getHierarchy().getRoot(), parentCategoryInterface, categoryNode)
                        parentCategoryInterface.addChild(categoryInterface)
                    index += 1
            return parentCategoryInterface
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.GET, e)
            return None

    def getAll(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "CategoryInterface" for base in type(args[0]).__mro__)):
            return CategoryLoader.__dict__["getAll_j1_1"].__get__(self, CategoryLoader)(*args)
        if len(args) == 1:
            return CategoryLoader.__dict__["getAll_j1_2"].__get__(self, CategoryLoader)(*args)
        implementation = CategoryLoader.__dict__.get("getAll_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, CategoryLoader)(*args)
        return super(CategoryLoader, self).getAll(*args)
    

    @java_hints(loadedCategoryInterface="CategoryInterface", categoryNodeList="NodeList")
    def addProperties(self, loadedCategoryInterface, categoryNodeList):
        with self._lock:
            return CategoryLoader.__dict__["_addProperties_unlocked"].__get__(self, CategoryLoader)(loadedCategoryInterface, categoryNodeList)

    @java_hints(loadedCategoryInterface="CategoryInterface", categoryNodeList="NodeList")
    def _addProperties_unlocked(self, loadedCategoryInterface, categoryNodeList):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.properties.CategoryProperties import CategoryProperties
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if categoryNodeList is not None:
                index = 0
                while index < categoryNodeList.getLength():
                    categoryNode = categoryNodeList.item(index)
                    if categoryNode is not None and java_compare_to(categoryNode.getNodeName(), CategoryData.getInstance().NAME) == 0:
                        categoryPropertiesInterface = CategoryProperties(categoryNode)
                        loadedCategoryInterface.addChildProperty(categoryPropertiesInterface)
                    index += 1
            return loadedCategoryInterface
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.GET, e)
            return None
# from org.allbinary.business.category.CategoryData import CategoryData
# from org.allbinary.business.category.CategoryFactoryInterface import CategoryFactoryInterface
# from org.allbinary.business.category.CategoryInterface import CategoryInterface
# from org.allbinary.business.category.properties.CategoryProperties import CategoryProperties
# from org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


